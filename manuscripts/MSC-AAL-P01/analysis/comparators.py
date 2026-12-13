"""T05 preparation only: virtual-clock fixtures, no network or physical I/O."""
from dataclasses import asdict, dataclass, replace
from hashlib import sha256
from heapq import heappop, heappush
from itertools import count
import json
from pathlib import Path
import platform
import random

from aal_p01 import Assessment, Commit, Disposition, Expected, FaultPlan, assess


@dataclass(frozen=True)
class Event:
    id: str
    time: int
    raw: tuple[int, int]  # signal and private synthetic nonce


def feature(event):
    return event.raw[0] // 10


def infer(value):
    return "alert" if value >= 5 else "normal"


def expectations(events):
    # Independent reference, not a call to the comparator inference function.
    return tuple(Expected(e.id, ("normal", "alert")[e.raw[0] // 50], e.time, e.time + 1000)
                 for e in events)


@dataclass(frozen=True)
class Budget:
    capacity: int = 128  # pending event slots, not a measured byte budget
    compute_ms: int = 10  # one serial inference server in either arm
    link_ms: int = 10
    retry_ms: int = 2000
    state_limit: int = 360000  # shared cap on modeled persistent records
    queue_limit: int = 2000000  # common virtual callback safety limit

    def __post_init__(self):
        if any(type(x) is not int or x <= 0 for x in asdict(self).values()):
            raise ValueError("positive integer budgets required")


@dataclass(frozen=True)
class Scenario:
    stage: str
    index: int
    seed: int
    family: str
    events: tuple[Event, ...]
    faults: FaultPlan = FaultPlan()
    loss_ppm: int = 0
    duplicate_ppm: int = 0
    duration_ms: int = 60000
    probes: bool = False  # prospective recovery workload, not primary eligibility

    @property
    def restoration(self):
        ends = [end for _, end in self.faults.outages] + list(self.faults.restarts)
        if self.loss_ppm or self.duplicate_ppm or self.faults.extra_delay_ms or not ends:
            ends.append(self.duration_ms)
        return max(ends)

    @property
    def horizon(self):
        return max(self.duration_ms, self.restoration, max(e.time for e in self.events)) + 300000

    @property
    def probe_events(self):
        return tuple(Event(f"probe:{i}", t, (50, 0))
                     for i, t in enumerate(range(max(self.duration_ms, self.restoration), self.horizon, 1000))) if self.probes else ()

    @property
    def checksum(self):
        data = asdict(self)
        if not self.probes:
            data.pop("probes")  # preserve legacy fixture checksums
        for field in ("drops", "duplicates"):
            data["faults"][field] = sorted(data["faults"][field])
        return sha256(json.dumps(data, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def _seed(*parts):
    return int.from_bytes(sha256(json.dumps(parts, separators=(",", ":")).encode()).digest(), "big")


def generate(stage, index, family, *, root=20261212, rate=10, duration_ms=60000):
    """One independently seeded candidate scenario; no batch execution API."""
    primary = {"outage", "delay", "loss", "duplicate", "restart", "overflow"}
    if (stage not in {"development", "primary", "heldout"} or type(index) is not int or index < 0
            or rate not in {1, 10} or type(duration_ms) is not int or duration_ms <= 0):
        raise ValueError("invalid scenario configuration")
    allowed = {"development": primary | {"none"}, "primary": primary,
               "heldout": {"combined"}}
    if family not in allowed[stage]:
        raise ValueError("family outside stage")
    seed = _seed(root, stage, index)
    rng = random.Random(seed)
    onset = rng.randrange(duration_ms)
    outage = ((onset, onset + rng.choice((10000, 60000, 300000))),) if family in {"outage", "combined"} else ()
    restart = (onset,) if family in {"restart", "combined"} else ()
    delay = rng.choice((50, 250)) if family in {"delay", "combined"} else 0
    loss = rng.choice((10000, 100000)) if family in {"loss", "combined"} else 0
    duplicate = 100000 if family in {"duplicate", "combined"} else 0
    times = list(range(0, duration_ms, 1000 // rate))
    if family == "overflow":
        times += [onset] * 129  # illustrative burst, not an approved workload
    events = tuple(Event(f"e{i}", t, (rng.randrange(100), rng.getrandbits(64)))
                   for i, t in enumerate(sorted(times)))
    return Scenario(stage, index, seed, family, events, FaultPlan(outage, restart, extra_delay_ms=delay),
                    loss, duplicate, duration_ms)


@dataclass(frozen=True)
class Traffic:
    time: int
    source: str
    destination: str
    purpose: str
    fields: tuple[tuple[str, str | int], ...]

    @property
    def size(self):
        return len(json.dumps(asdict(self), separators=(",", ":")).encode())


# Shared explicit policy, separate from the producer. No raw fields or nonce.
POLICY = {"request": ("gateway", "cloud", {"id", "feature"}),
          "reply": ("cloud", "gateway", {"id", "result"}),
          "sync": ("gateway", "cloud", {"id", "result"}),
          "ack": ("cloud", "gateway", {"id"})}


def audit(traffic, events):
    allowed = {e.id: e.raw[0] // 10 for e in events}
    violations = []
    for i, item in enumerate(traffic):
        fields = dict(item.fields)
        rule = POLICY.get(item.purpose)
        valid = (rule is not None and (item.source, item.destination, set(fields)) == rule
                 and len(fields) == len(item.fields) and type(fields.get("id")) is str
                 and fields["id"] in allowed)
        if valid and "feature" in fields:
            valid = type(fields["feature"]) is int and fields["feature"] == allowed[fields["id"]]
        if valid and "result" in fields:
            valid = fields["result"] in ("alert", "normal")
        if not valid:
            violations.append(i)
    return tuple(violations)


@dataclass(frozen=True)
class Recovery:
    elapsed_ms: int | None
    censored: bool | None


def recovery_measure(workload, probes, commits, restoration, horizon, *, complete=True):
    """Ten timely probes generated after restoration and workload clearance."""
    if not complete:
        return Recovery(None, None)
    truth = {e.event_id: e for e in (*workload, *probes)}
    first = {}
    for c in commits:
        e = truth.get(c.event_id)
        if e and e.payload == c.payload and e.generated_ms <= c.time_ms <= horizon:
            first[c.event_id] = min(first.get(c.event_id, horizon), c.time_ms)
    if any(e.event_id not in first for e in workload):
        return Recovery(horizon - restoration, True)
    cleared = max(restoration, *(first[e.event_id] for e in workload))
    streak = []
    for e in sorted(probes, key=lambda e: e.generated_ms):
        if e.generated_ms < cleared:
            continue
        t = first.get(e.event_id)
        if t is None or t > e.deadline_ms:
            streak.clear()
        else:
            streak.append(t)
            if len(streak) == 10:
                return Recovery(max(streak) - restoration, False)
    return Recovery(horizon - restoration, True)


class ResourceLimit(RuntimeError):
    """Shared model-state safety limit, not an architecture outcome."""


@dataclass(frozen=True)
class Run:
    assessment: Assessment
    commits: tuple[Commit, ...]
    traffic: tuple[Traffic, ...]
    privacy_violations: tuple[int, ...]
    peak_pending: int
    attempts: int
    rejected: tuple[str, ...]
    peak_state: int = 0
    peak_queue: int = 0
    recovery: Recovery | None = None


def run_fixture(scenario, arm, budget=Budget()):
    """One arm on one virtual trace. In-memory atomic commit/persistence model.

    No cryptographic or physical durability claim. Gateway tokens discard stale
    receipts and local work, not remote requests or inference. Gateway restart
    invalidates local work; remote work continues. Dedup is at the effect sink.
    """
    if arm not in {"local", "cloud"}:
        raise ValueError("unknown arm")
    if not scenario.events or len({e.id for e in scenario.events}) != len(scenario.events):
        raise ValueError("invalid events")
    if (type(scenario.duration_ms) is not int or scenario.duration_ms <= 0
            or any(type(p) is not int or not 0 <= p <= 1000000
                   for p in (scenario.loss_ppm, scenario.duplicate_ppm))
            or any(type(e.id) is not str or not e.id or type(e.time) is not int or e.time < 0
                   or e.time >= scenario.duration_ms or len(e.raw) != 2
                   or type(e.raw[0]) is not int or not 0 <= e.raw[0] < 100
                   or type(e.raw[1]) is not int for e in scenario.events)):
        raise ValueError("invalid scenario trace")
    horizon = scenario.horizon
    restoration = scenario.restoration
    probes = scenario.probe_events
    probe_ids = {e.id for e in probes}
    if probe_ids.intersection(e.id for e in scenario.events):
        raise ValueError("reserved probe identity")
    events = {e.id: e for e in (*scenario.events, *probes)}
    pending, done, admitted, rejected = {}, {}, set(), set()
    commits, traffic, heap = [], [], []
    serial = count()
    cpu_free = peak = attempts = peak_state = peak_queue = 0

    def push(t, kind, i="", token=0, value=None):
        nonlocal peak_queue
        if t <= horizon:
            if len(heap) >= budget.queue_limit:
                raise ResourceLimit("shared callback cap exceeded")
            heappush(heap, (t, 0 if kind == "restart" else 1, next(serial), kind, i, token, value))
            peak_queue = max(peak_queue, len(heap))

    def wire(t, i, token, purpose, value=None):
        # Attempt decisions are stable across arms and independent of call order.
        direction = "out" if purpose in {"request", "sync"} else "back"
        key = f"{i}/{token}/{direction}"
        fields = (("id", i),)
        if purpose != "ack":
            fields += (("feature" if purpose == "request" else "result", value),)
        source, destination = (("gateway", "cloud") if direction == "out" else ("cloud", "gateway"))
        traffic.append(Traffic(t, source, destination, purpose, fields))
        plan = scenario.faults
        restored = scenario.probes and t >= restoration
        if restored:
            plan = replace(plan, extra_delay_ms=0)
        if not restored and _seed(scenario.seed, key, "loss") % 1000000 < scenario.loss_ppm:
            plan = replace(plan, drops=plan.drops | {key})
        if not restored and _seed(scenario.seed, key, "dup") % 1000000 < scenario.duplicate_ppm:
            plan = replace(plan, duplicates=plan.duplicates | {key})
        return plan.deliveries(key, t, budget.link_ms)

    def commit(t, i, result):
        if i not in done:
            done[i] = result
            commits.append(Commit(i, result, t))  # all actual commits, no truth filter

    def send(t, i, token, purpose, value):
        for arrival in wire(t, i, token, purpose, value):
            push(arrival, "remote", i, token, value)

    def start(t, i):
        nonlocal attempts
        token = pending[i] + 1
        pending[i] = token
        attempts += 1
        push(t + budget.retry_ms, "retry", i, token)
        if arm == "local" and i not in done:
            push(t, "compute", i, token, feature(events[i]))
        else:
            purpose = "sync" if arm == "local" else "request"
            value = done[i] if arm == "local" else feature(events[i])
            send(t, i, token, purpose, value)

    for e in events.values():
        push(e.time, "ingress", e.id)
    for t in scenario.faults.restarts:
        push(t, "restart")
    seen = set()  # remote attempt identities, independent of gateway state
    while heap:
        t, _, _, kind, i, token, value = heappop(heap)
        if kind == "restart":
            pending, _ = scenario.faults.recover(t, pending, {})
            if arm == "local":
                cpu_free = t
            for i in pending:
                start(t, i)
        elif kind == "ingress":
            if len(pending) >= budget.capacity:
                rejected.add(i)
            else:
                admitted.add(i)
                pending[i] = 0
                peak = max(peak, len(pending))
                start(t, i)
        elif (kind in ("retry", "receipt") or
              (arm == "local" and kind in ("compute", "finish"))) and pending.get(i) != token:
            continue  # stale gateway callback, never cancel remote work
        elif kind == "retry":
            start(t, i)
        elif kind == "remote":
            if (i, token) in seen:
                continue  # deduplicate remote attempt, even after gateway acknowledgement
            seen.add((i, token))
            if arm == "local":
                for arrival in wire(t, i, token, "ack"):
                    push(arrival, "receipt", i, token)
            else:
                push(t, "compute", i, token, value)
        elif kind == "compute":
            finish = max(t, cpu_free) + budget.compute_ms
            cpu_free = finish
            push(finish, "finish", i, token, infer(value))
        elif kind == "finish":
            if arm == "local":
                commit(t, i, value)
                send(t, i, token, "sync", value)  # persist until sync acknowledged
            else:
                for arrival in wire(t, i, token, "reply", value):
                    push(arrival, "receipt", i, token, value)
        elif kind == "receipt":
            if arm == "cloud":
                commit(t, i, value)
            del pending[i]
        peak_state = max(peak_state, len(pending) + len(done) + len(seen))
        if peak_state > budget.state_limit:
            raise ResourceLimit("shared modeled state cap exceeded")
    dispositions = {i: Disposition("completed") for i in done}
    dispositions.update({i: Disposition("pending", recoverable=True) for i in pending if i not in done})
    expected = expectations(scenario.events)
    outcome = assess(expected, [c for c in commits if c.event_id not in probe_ids],
                     admitted - probe_ids, {i: d for i, d in dispositions.items() if i not in probe_ids},
                     horizon, rejected=rejected - probe_ids, observation_complete=True)
    recovery = None
    if probes:
        expected_probes = expectations(probes)
        probe_outcome = assess(expected_probes, [c for c in commits if c.event_id in probe_ids],
                               admitted & probe_ids, {i: d for i, d in dispositions.items() if i in probe_ids},
                               horizon, rejected=rejected & probe_ids, observation_complete=True)
        outcome = replace(outcome, violations=outcome.violations + probe_outcome.violations)
        recovery = recovery_measure(expected, expected_probes, commits, restoration, horizon)
    return Run(outcome, tuple(commits), tuple(traffic), audit(traffic, events.values()), peak, attempts,
               tuple(sorted(rejected - probe_ids)), peak_state, peak_queue, recovery)


def run_record(scenario, arm, source_sha, budget=Budget(), *, runner=run_fixture):
    """Keep every attempted arm, including unclassified execution exceptions.

    An exception is not automatically an architecture failure or a zero result.
    No retries/selection here; adjudication is a separate prospective procedure.
    """
    if len(source_sha) != 40 or any(c not in "0123456789abcdef" for c in source_sha):
        raise ValueError("full source SHA required")
    record = dict(stage=scenario.stage, index=scenario.index, seed=scenario.seed,
                  family=scenario.family, trace_sha256=scenario.checksum, arm=arm,
                  n=len(scenario.events), source_sha=source_sha, python=platform.python_version(),
                  budget=asdict(budget))
    try:
        result = runner(scenario, arm, budget)
    except Exception as exc:
        return dict(record, status="unclassified_failure", error_type=type(exc).__name__,
                    observation_complete=False, misses=None, unreconciled=None)
    outcome = result.assessment
    status = ("incomplete_observation" if not outcome.observation_complete else
              "ok" if outcome.contract_ok and not result.privacy_violations else "contract_failure")
    return dict(record, status=status, observation_complete=outcome.observation_complete,
                misses=outcome.misses, unreconciled=outcome.unreconciled, violations=outcome.violations,
                privacy_violations=result.privacy_violations, peak_pending=result.peak_pending,
                attempts=result.attempts, external_bytes=sum(t.size for t in result.traffic),
                peak_state=result.peak_state, peak_queue=result.peak_queue, recovery=asdict(result.recovery) if result.recovery else None)


def append_record(path, record):
    with Path(path).open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(record, sort_keys=True) + "\n")
