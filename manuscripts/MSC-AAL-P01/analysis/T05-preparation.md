# T05 preparation: virtual comparators, not an activated benchmark

2026-12-12. Proposed parameters only; no protocol freeze or owner GO.

## Implementation and unit evidence

One standard-library event loop in [comparators.py](comparators.py) represents both arms. Both use a serial inference server, equal pending-slot capacity, identical features/inference, shared gateway effect semantics, fixed retry timeout and common injected fault trace. Local-first commits locally before synchronizing; cloud-first buffers at the gateway and commits only upon the remote response. The T03 fault adapter and independent outcome oracle are reused. The independent expectation uses the raw synthetic signal threshold, while the implementation uses its integer decile and threshold 5. All 100 admissible signal values agree; the nonce is irrelevant. The observer retains actual commits, and the oracle checks independently generated expectations.

The candidate generator uses SHA-256-derived seeds from (root, stage, index), plus keyed attempt/direction fault decisions; repeated runs with the same configuration replay deterministically. Index must be globally unique within a stage, across families and workload choices. Do not select or reuse seeds based on outcomes. This is a pseudorandom independence design, not empirical proof of independence. The combined family is excluded from development and primary generation; it is reserved for held-out evaluation. No evaluation schedule or batch execution has been run.

Traffic audit checks source, destination, purpose, exact fields, duplicate field names, known event ID and permitted decile/result values. The modeled serialized byte count covers attempted messages at the boundary, not measured physical bytes or duplicated packets in transit. No raw signal or nonce is exported. There is no real socket, cryptographic authentication, retention measurement or physical durability; these are synthetic policy and persistence fixtures, not proof of deployed security. The two arms have equal logical pending slots and one modeled compute server, not a measured total byte/CPU budget. In-memory gateway persistence/atomic commit, virtual clocks, timeout handling and remote compute continuation on gateway restart are explicit assumptions. Resource allocation and physical transport overhead require qualification before claims beyond this model.

The manifest helpers retain one record per explicitly attempted arm with seed, stage, index, family, source SHA (supplied by caller), budget, trace checksum, planned denominator, status and available metrics. Execution exceptions are unclassified with null outcomes, not automatically losses or zeroes. A simulated contract failure remains a failed record. Future batch orchestration must record planned attempts before execution, preserve partial traces and process-abort failures, distinguish architecture-caused versus shared-harness failures without looking at contrasts, and use identical seeds for documented retries. Current append-only JSONL helper alone does not provide crash-safe orchestration.

## Candidate parameters for owner decision

| Parameter | Proposal, not approved |
| --- | --- |
| Primary sample | 8200 independent scenario pairs, conditional on T04 precision design |
| Primary strata | Network faults (outage, delay, loss, duplicate) 0.25; gateway/resource faults (restart, overflow) 0.75 |
| Allocation | 2050 and 6150; independent family draws uniformly within each stratum; independently draw workload rates 1 or 10 events/s with equal probability |
| Trace | 60 s generation, one synthetic service class, deadline 1000 ms, horizon 300 s after later of scheduled end and restoration |
| Resources | 128 pending slots, one serial 10 ms inference server, 10 ms one-way base latency, 2000 ms timeout; 129 extra simultaneous events for candidate overflow fixture |
| Faults | Outage 10/60/300 s; extra one-way delay 50/250 ms; loss 1/10 percent; duplicate 10 percent; onset sampled within generation; one instantaneous modeled gateway restart; applicable severity sampled uniformly |
| H2 | Combined faults held out; separate independent allocation and simultaneous error control to be approved; no evaluation seeds allocated |
| Inference | Fixed 95 percent Hoeffding interval; stratified percentile bootstrap descriptive sensitivity; illustrative SESOI 0.02 and half-width 0.03 |
| Development | Existing proposal of 20 independent development pairs, not yet run |

The stratum weights and workload/fault choices are illustrative engineering assumptions, not estimated AAL prevalence. Approve or revise them prospectively; if not proportional, recompute the weighted Hoeffding bound. The generator accepts family and rate arguments; a future schedule must sample them with a separate reproducible namespace, assign unique stage/index values, and retain every planned pair. Do not infer independence from different seeds alone. H2 sample size, probe scheduling/recovery censoring, full raw metric capture, retention/authentication model, actual budgets and allocation feasibility remain to be resolved before freezing the protocol.

## Executed preparation checks

Python 3.13.5, x86_64; from repository root:

```sh
python -B -m unittest discover -s tests -p test_aal_comparators.py -v
```

Actual result: 11 tests, OK (0.031 s). Exact code blob 461653d398c59bc165641e2d9cc74d3017ddf03b; test blob ae5a55c96bb1e909aa8faf12ed0f5f61822535a6; reused oracle blob d7049fab6f3e399160ed41a16c4cfba72371cb13. Test coverage includes no-fault equivalence, all feature values, outage retry, duplicate/lost acknowledgement, restart, rejection, durable pending, seed namespaces, disclosure negatives, failure manifest and replay.

Single repeated development no-fault fixture, 600 events at 10/s, trace SHA-256 5725e6d0db0d2f8575843326100a16838a6a172277b3ca8a104adf12e5d80707. Both arms: 600 correct timely effects, zero misses/unreconciled, no oracle or disclosure violation, 600 attempts each, peak pending 1. Five wall-clock pair timings (seconds): 0.040285, 0.084090, 0.038924, 0.037016, 0.031787. Median 0.038924 s. Separate tracemalloc run: 1047016 bytes peak Python allocation for the pair; not process RSS or hardware capacity. Reproduction snippet (development fixture only):

```python
import time, statistics, tracemalloc
from comparators import generate, run_fixture
s = generate("development", 0, "none", rate=10, duration_ms=60000)
times = []
for _ in range(5):
    t = time.perf_counter()
    results = [run_fixture(s, a) for a in ("local", "cloud")]
    times.append(time.perf_counter() - t)
    assert all(r.assessment.contract_ok and not r.privacy_violations
               and r.assessment.misses == 0 for r in results)
print(statistics.median(times), statistics.median(times)*8200)
tracemalloc.start()
results = [run_fixture(s, a) for a in ("local", "cloud")]
print(tracemalloc.get_traced_memory()[1])
tracemalloc.stop()
```

Use PYTHONPATH=manuscripts/MSC-AAL-P01/analysis. The linear no-fault extrapolation is 319.18 s (about 5.32 min) for primary pairs only, excluding trace generation, manifest serialization, fault retries, H2 and pilot. Not a runtime guarantee. With at most 729 generated events, horizon at most 660000 ms and one restart, a deliberately loose event-count upper bound is 2*8200*729*(1+ceil(660000/2000)+1)=3969259200 attempts. Thus the nominal case is computationally light, but worst-case feasibility is not established by this measurement. A bounded development workload/resource check is needed before authorizing the full run. No primary or held-out architecture experiments or development pilot were executed.

## Decision

Preparation is partial until technical review and prospective owner decision. No final n/SESOI/weights, protocol freeze, publication, activation, merge or spending authorized. The study remains concept/deferred; this file is preparation evidence, not results of H1/H2.
