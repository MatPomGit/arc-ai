"""Synthetic T03 primitives; integer virtual milliseconds, no physical I/O."""
from collections import Counter
from dataclasses import dataclass
from math import inf


def _time(value):
    if type(value) is not int or value < 0:
        raise ValueError("expected nonnegative integer milliseconds")


@dataclass(frozen=True)
class Expected:
    event_id: str
    payload: str
    generated_ms: int
    deadline_ms: int  # absolute, inclusive


@dataclass(frozen=True)
class Commit:
    event_id: str
    payload: str
    time_ms: int


@dataclass(frozen=True)
class Disposition:
    status: str
    durable: bool = True
    recoverable: bool = False  # independently verified retained state for pending


@dataclass(frozen=True)
class Assessment:
    n: int
    misses: int | None
    unreconciled: int | None
    violations: tuple[str, ...]
    observation_complete: bool

    @property
    def contract_ok(self):
        return self.observation_complete and not self.violations


def assess(expected, commits, admitted, dispositions, horizon_ms, *, rejected, observation_complete):
    """Independent expectations and unfiltered commits; logical gate only.

    Admissions, explicit rejections and dispositions are independently observed
    through the horizon, not inferred from absence or transport ACKs.
    Rejection denotes a terminal rejection of an eligible identifier, not a
    failed transport attempt. Egress auditing remains a separate prerequisite.
    """
    _time(horizon_ms)
    expected = tuple(expected)
    truth = {e.event_id: e for e in expected}
    if not truth or len(truth) != len(expected):
        raise ValueError("expected nonempty unique event IDs")
    for e in expected:
        _time(e.generated_ms)
        _time(e.deadline_ms)
        if not e.event_id or not e.generated_ms < e.deadline_ms <= horizon_ms:
            raise ValueError("invalid expected event or deadline")
    if not observation_complete:
        return Assessment(len(truth), None, None, (), False)
    violations = set()
    first = {}
    counts = Counter()
    admitted = set(admitted)
    rejected = set(rejected)
    for i in truth.keys() - (admitted | rejected):
        violations.add(f"unaccounted_ingress:{i}")
    for i in admitted - truth.keys():
        violations.add(f"unknown_admission:{i}")
    for i in rejected - truth.keys():
        violations.add(f"unknown_rejection:{i}")
    for i in admitted & rejected:
        violations.add(f"conflicting_ingress:{i}")
    for i in dispositions:
        if i not in truth:
            violations.add(f"unknown_disposition:{i}")
        elif i not in admitted:
            violations.add(f"disposition_without_admission:{i}")
    for effect in commits:
        _time(effect.time_ms)
        if effect.time_ms > horizon_ms:
            continue
        i = effect.event_id
        counts[i] += 1
        if counts[i] > 1:
            violations.add(f"duplicate:{i}")
        if i in truth and i not in admitted:
            violations.add(f"commit_without_admission:{i}")
        if i not in truth:
            violations.add(f"unknown:{i}")
        elif effect.time_ms < truth[i].generated_ms or effect.payload != truth[i].payload:
            violations.add(f"incorrect:{i}")
        else:
            first[i] = min(first.get(i, inf), effect.time_ms)
    for i, record in dispositions.items():
        if record.status == "completed" and i not in first:
            violations.add(f"false_completion:{i}")
    for i in admitted & truth.keys():
        record = dispositions.get(i)
        if i not in first and not (record and record.durable and (
            record.status == "failed" or (record.status == "pending" and record.recoverable)
        )):
            violations.add(f"silent_loss:{i}")
    return Assessment(len(truth), sum(first.get(i, inf) > e.deadline_ms for i, e in truth.items()),
                      len(truth) - len(first), tuple(sorted(violations)), True)


@dataclass(frozen=True)
class FaultPlan:
    """Explicit attempt IDs shared by both arms; no order-dependent RNG.

    Outages are half-open [start,end), restarts precede arrivals at equal time.
    A lost attempt returns no deliveries; caller owns retry and durable state.
    """
    outages: tuple[tuple[int, int], ...] = ()
    restarts: tuple[int, ...] = ()
    drops: frozenset[str] = frozenset()
    duplicates: frozenset[str] = frozenset()
    extra_delay_ms: int = 0

    def __post_init__(self):
        _time(self.extra_delay_ms)
        for start, end in self.outages:
            _time(start)
            _time(end)
            if start >= end:
                raise ValueError("invalid outage")
        for t in self.restarts:
            _time(t)

    def deliveries(self, attempt_id, sent_ms, latency_ms):
        _time(sent_ms)
        _time(latency_ms)
        arrival = sent_ms + latency_ms + self.extra_delay_ms
        if attempt_id in self.drops or any(sent_ms < end and arrival >= start
                                           for start, end in self.outages):
            return ()
        if any(sent_ms < t <= arrival for t in self.restarts):
            return ()
        return (arrival, arrival) if attempt_id in self.duplicates else (arrival,)

    def recover(self, at_ms, durable, volatile):
        """Cold-restart fixture: restore durable records, discard volatile attempts."""
        _time(at_ms)
        if at_ms not in self.restarts:
            raise ValueError("restart not scheduled")
        return dict(durable), {}  # volatile state is intentionally lost
