"""Prospective pair schedule and durable ledger. No benchmark runner."""
from contextlib import closing, contextmanager
from dataclasses import asdict, dataclass, replace
import json
from pathlib import Path
import random
import sqlite3

from comparators import Budget, _seed, generate

NETWORK = ("outage", "delay", "loss", "duplicate")
GATEWAY = ("restart", "overflow")


@dataclass(frozen=True)
class Pair:
    stage: str
    index: int
    stratum: str
    family: str
    rate: int
    root: int

    def scenario(self):
        return replace(generate(self.stage, self.index, self.family, root=self.root,
                                rate=self.rate), probes=True)


def schedule(*, root=20261212, network=2050, gateway=6150, heldout=8200, development=20):
    """Fixed stratum counts, independent keyed family/rate draws. No arm runs."""
    groups = (("development", "development", development, NETWORK + GATEWAY),
              ("primary", "network", network, NETWORK),
              ("primary", "gateway", gateway, GATEWAY),
              ("heldout", "combined", heldout, ("combined",)))
    indices = {}
    for stage, stratum, n, families in groups:
        if type(n) is not int or n < 0:
            raise ValueError("nonnegative integer count required")
        for _ in range(n):
            index = indices.get(stage, 0)
            indices[stage] = index + 1
            rng = random.Random(_seed(root, "allocation", stage, index))
            yield Pair(stage, index, stratum, rng.choice(families), rng.choice((1, 10)), root)


def _json(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


@contextmanager
def _db(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("PRAGMA synchronous=FULL")
        db.execute("BEGIN IMMEDIATE")
        db.execute("""CREATE TABLE IF NOT EXISTS runs (
            stage TEXT, idx INTEGER, arm TEXT, plan TEXT NOT NULL,
            status TEXT NOT NULL, result TEXT, PRIMARY KEY(stage,idx,arm))""")
        yield db


def register(path, pair, source_sha, budget=Budget()):
    """Atomically register both arms before either starts. No replacement."""
    if len(source_sha) != 40 or any(c not in "0123456789abcdef" for c in source_sha):
        raise ValueError("full source SHA required")
    s = pair.scenario()
    plan = _json(dict(pair=asdict(pair), seed=s.seed, trace_sha256=s.checksum,
                      n=len(s.events), source_sha=source_sha, budget=asdict(budget)))
    with _db(path) as db:
        db.executemany("INSERT INTO runs VALUES (?,?,?,?,'planned',NULL)",
                       [(pair.stage, pair.index, arm, plan) for arm in ("local", "cloud")])


def _validate_result(result, plan, pair, arm):
    """Check result identity and outcome semantics before irreversible commit."""
    keys = ("seed", "trace_sha256", "n", "source_sha", "budget")
    if (any(result.get(k) != plan[k] for k in keys) or
            (result.get("stage"), result.get("index"), result.get("arm"), result.get("family"))
            != (pair.stage, pair.index, arm, pair.family)):
        raise ValueError("result does not match registered plan")
    if any(type(result.get(k)) is not int for k in ("seed", "n", "index")):
        raise ValueError("invalid result identity types")
    status = result.get("status")
    if status not in ("ok", "contract_failure", "incomplete_observation", "unclassified_failure"):
        raise ValueError("invalid result status")
    complete = status in ("ok", "contract_failure")
    if result.get("observation_complete") is not complete:
        raise ValueError("inconsistent observation status")
    if not all(k in result for k in ("misses", "unreconciled")):
        raise ValueError("missing outcome counts")
    misses, unreconciled = result["misses"], result["unreconciled"]
    if complete:
        if (type(misses) is not int or type(unreconciled) is not int or
                not 0 <= unreconciled <= misses <= plan["n"]):
            raise ValueError("invalid outcome counts")
        logical = result.get("violations")
        disclosure = result.get("privacy_violations")
        if (not isinstance(logical, (list, tuple)) or
                not all(isinstance(v, str) and v for v in logical) or
                not isinstance(disclosure, (list, tuple)) or
                not all(type(v) is int and v >= 0 for v in disclosure)):
            raise ValueError("invalid violation records")
        if bool(logical or disclosure) != (status == "contract_failure"):
            raise ValueError("inconsistent contract status")
    elif misses is not None or unreconciled is not None:
        raise ValueError("incomplete observations require null counts")


def transition(path, pair, arm, *, result=None):
    """Persist start, or terminal result. Interrupted attempts stay visible."""
    old, new, payload = "planned", "running", None
    if result is not None:
        old, new, payload = "running", "finished", _json(result)
    with _db(path) as db:
        row = db.execute("SELECT plan FROM runs WHERE stage=? AND idx=? AND arm=?",
                         (pair.stage, pair.index, arm)).fetchone()
        if row is None:
            raise ValueError("unregistered arm")
        plan = json.loads(row[0])
        if plan["pair"] != asdict(pair):
            raise ValueError("pair does not match registered plan")
        if result is not None:
            _validate_result(result, plan, pair, arm)
        cur = db.execute("UPDATE runs SET status=?, result=? WHERE stage=? AND idx=? AND arm=? AND status=?",
                         (new, payload, pair.stage, pair.index, arm, old))
        if cur.rowcount != 1:
            raise ValueError("invalid or repeated transition")


def records(path):
    """Unfinished running records remain unclassified, not zero losses."""
    if not Path(path).exists():
        raise FileNotFoundError(path)
    with _db(path) as db:
        return [(stage, idx, arm, json.loads(plan), status, json.loads(result) if result else None)
                for stage, idx, arm, plan, status, result in db.execute(
                    "SELECT stage,idx,arm,plan,status,result FROM runs ORDER BY stage,idx,arm")]
