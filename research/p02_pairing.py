"""Synthetic trial-marker QA for MSC-AFFECT-P02.

The inputs use an explicitly normalized nanosecond clock. Clock IDs are
caller declarations, not proof of synchronization. No signals are loaded;
the output contains aggregate counts only, never trial/person identifiers.
"""
from collections import Counter
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Marker:
    person: str
    run: str
    trial: str
    stimulus: str
    clock: str
    onset_ns: int
    end_ns: int

    @property
    def key(self) -> tuple[str, str, str]:
        return self.person, self.run, self.trial

    def validate(self) -> None:
        if any(not isinstance(s, str) or not s.strip() or s.strip() != s
               for s in (*self.key, self.stimulus, self.clock)):
            raise ValueError("Invalid trial metadata")
        if (type(self.onset_ns) is not int or type(self.end_ns) is not int
                or self.onset_ns >= self.end_ns):
            raise ValueError("Invalid marker interval")


@dataclass(frozen=True)
class Rating:
    marker: Marker
    felt_valence: int
    response_onset_ns: int  # Observed beginning of the response phase.

    def validate(self) -> None:
        self.marker.validate()
        if type(self.felt_valence) is not int or not 1 <= self.felt_valence <= 9:
            raise ValueError("Expected a coded felt-valence rating from 1 to 9")
        if type(self.response_onset_ns) is not int or self.response_onset_ns < self.marker.end_ns:
            raise ValueError("Response onset precedes the end of the stimulus interval")


def _index(markers: Iterable[Marker]) -> dict[tuple[str, str, str], list[Marker]]:
    groups = {}
    for marker in markers:
        marker.validate()
        groups.setdefault(marker.key, []).append(marker)
    return groups


def audit_pairing(eeg: Iterable[Marker], face: Iterable[Marker],
                  ratings: Iterable[Rating], *, tolerance_ns: int) -> dict:
    """Count complete, unambiguous marker triples on a common declared clock.

    A repeated stimulus is permitted across trials, but a repeated full
    (person, run, trial) key in any stream is ambiguous. All unmatched keys
    remain in the union denominator. Reasons are mutually exclusive in the
    order missing/duplicate, stimulus, clock, post-response, no overlap, timing.
    Intervals are half-open. The response onset must be independently observed,
    not inferred from a rating completion time. The union counts only keys
    appearing in at least one stream; an external trial manifest is required
    to detect attempts absent from every stream.
    """
    if type(tolerance_ns) is not int or tolerance_ns < 0:
        raise ValueError("Tolerance must be a nonnegative integer")
    rating_rows = tuple(ratings)
    for rating in rating_rows:
        rating.validate()
    streams = dict(eeg=_index(eeg), face=_index(face),
                   rating=_index(r.marker for r in rating_rows))
    response = {r.marker.key: r.response_onset_ns for r in rating_rows}
    keys = set().union(*(s.keys() for s in streams.values()))
    reasons = Counter(dict.fromkeys(("ambiguous_or_missing", "stimulus_mismatch",
                                      "clock_mismatch", "post_response",
                                      "no_common_overlap", "timing_mismatch", "aligned_markers"), 0))
    missing = {name: len(keys - stream.keys()) for name, stream in streams.items()}
    duplicates = {name: sum(len(v) > 1 for v in stream.values())
                  for name, stream in streams.items()}
    for key in keys:
        triples = [stream.get(key, []) for stream in streams.values()]
        if any(len(group) != 1 for group in triples):
            reasons["ambiguous_or_missing"] += 1
            continue
        e, f, target = (group[0] for group in triples)
        if len({e.stimulus, f.stimulus, target.stimulus}) != 1:
            reasons["stimulus_mismatch"] += 1
        elif len({e.clock, f.clock, target.clock}) != 1:
            reasons["clock_mismatch"] += 1
        elif max(e.end_ns, f.end_ns) > response[key]:
            reasons["post_response"] += 1
        elif max(e.onset_ns, f.onset_ns, target.onset_ns) >= min(e.end_ns, f.end_ns, target.end_ns):
            reasons["no_common_overlap"] += 1
        elif (max(e.onset_ns, f.onset_ns, target.onset_ns)
              - min(e.onset_ns, f.onset_ns, target.onset_ns) > tolerance_ns
              or max(e.end_ns, f.end_ns, target.end_ns)
              - min(e.end_ns, f.end_ns, target.end_ns) > tolerance_ns):
            reasons["timing_mismatch"] += 1
        else:
            reasons["aligned_markers"] += 1
    return {"data_qualification": "not_assessed", "union_trials": len(keys),
            "unique_trials": {name: len(stream) for name, stream in streams.items()},
            "duplicate_keys": duplicates, "missing_keys": missing,
            "classification": dict(reasons)}
