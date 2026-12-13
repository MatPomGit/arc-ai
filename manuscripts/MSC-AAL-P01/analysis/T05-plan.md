# T05: final prospective parameter proposal and preparation evidence

2026-12-12. Proposed, not approved or frozen. No benchmark or pilot execution.

## Candidate design for owner approval

| Parameter | Proposed value |
| --- | --- |
| Primary | 8200 pairs: network 2050, gateway/resource 6150; weights 0.25/0.75 |
| Family sampling | Uniform within each stratum: outage/delay/loss/duplicate; restart/overflow, respectively |
| Workload | Independent uniform draw of 1 or 10 events/s; 60 s generation; candidate burst of 129 extra events in overflow |
| Held-out H2 | 8200 further independent pairs, combined fault family only; disjoint seed namespace; one family, Bonferroni K=1 |
| Development | 20 pairs, separate seeds; not executed |
| Inference | Fixed 95% Hoeffding, half-width <=0.03 with proportional allocation; stratified bootstrap descriptive, SESOI 0.02 illustrative |
| Timing | Deadline 1000 ms, 10 ms serial inference, 10 ms one-way link, timeout 2000 ms |
| Faults | As specified in T05-preparation.md; delay/loss/duplication stop for sends at final scheduled restoration in probe mode |
| Resource model | Equal 128 pending slots, one serial inference server, 360000 counted state records, 2000000 queued callbacks maximum in each arm |
| Recovery | 1 probe/s for 300 s from later of generation end and restoration; common horizon |

H2 is conditional on H1 and the common contract. For a single held-out family, 8200 pairs give the same distribution-free half-width sqrt(2 ln(40)/8200)=0.0299954. This is a precision criterion, not a power guarantee; if more families are approved use alpha/K and recalculate per-family allocation before evaluation. Total candidate design: 16400 evaluation pairs plus 20 development pairs. No evaluation schedule or full set of seeds was materialized, and no corresponding architecture runs occurred. Weights are engineering choices, not AAL prevalence estimates.

## Implementation

[benchmark_plan.py](benchmark_plan.py) emits pair descriptors with disjoint stage/index seed namespaces and a separate allocation RNG; fixed counts, independently sampled family and rate, common trace in both arms. Distinct seeds support a pseudorandom independence design, not proof of statistical independence. The SQLite ledger atomically registers both arms with immutable plan, source SHA, trace checksum, seed, denominator and budget; a committed start is retained after reopening, results must match plan identity, and duplicate registration/terminal overwrites fail. Running records after interruption remain unresolved, not zero losses. Exceptions retain null outcomes and their error type. SQLite synchronous=FULL is a local transactional durability mechanism, not a tested power-loss guarantee. No automatic retry or batch runner: preserve original records and define linked repeat/adjudication records before executing repeats. Partial raw traces are not persisted by this ledger.

[comparators.py](comparators.py) adds optional recovery probes. Their effects are checked separately and excluded from the primary/secondary workload denominators, but their correctness/disclosure violations still enter the common gate. Probe traffic and shared resource consumption are retained. The candidate recovery clock starts at last scheduled restoration (for sustained impairment or unspecified restoration, generation end is the reference); probes start after both restoration and generation end. Require all eligible workload effects to reconcile, then ten consecutive timely probes generated after clearance; a missed/late probe resets the streak. Permanent rejection/unreconciled workload or an insufficient streak is right-censored at the common horizon; incomplete observation yields null recovery. This is a conservative prospective operationalization; approve it before protocol freeze. For comparisons use a common restricted follow-up of 300 s from restoration. The probe workload is prospective and may affect late reconciliation; it must be identical across arms.

The same Budget enforces pending-slot capacity and one serialized compute server; modeled state count includes pending, completed and remote attempt identities, with shared safety cap. Callback count is limited and peaks recorded. Cap exceedance raises ResourceLimit and yields unclassified failure, never an invented architecture loss. These limits are not physical memory/CPU/bandwidth budgets: trace arrays, Python overhead and real cryptography/retention are not quantified. Full workload feasibility and byte-level equal-resource claims remain unverified. Do not extrapolate prior no-probe timings as new runtime estimates.

## Actual verification

Python 3.13.5, local exact-source unit tests:

    python -B -m unittest discover -s tests -p 'test_aal*.py' -v

21/21 PASS (0.152 s; 15 existing comparator tests + 6 new planning tests in the local fixture checkout). Checks: small 12-descriptor schedule and seed namespaces, transactional pair registration/reopen and refusal of mismatched/duplicate records, retained interruption and exception, inclusive probe deadline/reset/censor/incomplete observation, separate probe denominator and restored loss, both arms' state/queue guards. Exact Git blobs: comparators 07e6ad03a7083eeb292f3f88825001f2512d4512; plan 6c7a72aae709b8ae5e8cbea0753ed9dee5153d4c; tests 39e0c833b01634d8f6ba29391e8c0afe50798d1d. T03 oracle unchanged. No full repository local checkout, no new timing extrapolation or physical durability test.

## E4 correction of E5-T05-02

Before a terminal SQLite transition, validate the planned family and identity, strict observation/status consistency, integer outcome counts with 0 <= unreconciled <= misses <= n, null counts for incomplete/unclassified observations, and consistency of logical/disclosure violations with complete contract status. Invalid records are rejected transactionally; the running record remains unchanged. This validates record semantics, not independent proof of the recorded observations.

Actual local Python 3.13.5 execution in the partial fixture checkout: `python -B -m unittest discover -s tests -p 'test_aal*.py' -v`, 23/23 PASS in 0.207 s. Two new test methods cover 19 invalid variants (including missing count) with preserved running state, valid success and logical/disclosure contract failures, incomplete observation, and existing unclassified exception handling. Exact Git blobs: plan e666e99f2ef54d1d09b8024b58dca9d9961043ca, tests 2c4f420f13e6a848d59e002bc8bc4d5e0ecc1757. Comparator and oracle unchanged. Prior 21-test evidence retained as historical. No benchmark or pilot execution.

## Decision

T05 remains PARTIAL. Technical review, prospective owner approval of this proposal and protocol freeze/activation are separate. Do not launch primary, held-out or pilot runs, publish or merge on this receipt. The previous preparation evidence remains historical; the probe-enabled design is the candidate for future approval.

## Ponowny audyt T05 (2026-12-13)

Baza 6b8495fa34c0d9f9ac198176d711a94f3f6fad50. Zachowano warunkowo 8200 par głównych, 8200 H2 i 20 deweloperskich. Dla h=0,029995445 i ilustracyjnego SESOI=0,02 praktyczna przewaga wymaga kontrastu poniżej −0,049995445. Python potwierdził n_min=8198; nie jest to gwarancja mocy. Przed zamrożeniem po odrębnej zgodzie zmierzyć koszt i wykonalność na 20 parach; nie obniżać n po wynikach. Analizę ograniczonego czasu odzyskania cenzorować po 300 s od wspólnej referencji przywrócenia, niezależnie od dłuższego horyzontu rekoncyliacji. Zachowano poprzednią metodykę i dowody. Kontrola wykonana lokalnie w Pythonie, bez benchmarku: math.ceil(2*math.log(40)/0.03**2) = 8198; math.sqrt(2*math.log(40)/8200) = 0.029995445; -0.02 - h = -0.049995445. T05 PARTIAL. Formalna aktywacja, pełna wykonalność i CI na nowym HEAD niepotwierdzone.
