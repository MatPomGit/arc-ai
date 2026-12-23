# ROADMAP — MSC-AFFECT-P08

Plan kanoniczny, 2026-12-01. [Protokół](study.md), [manuskrypt](main.tex). Niniejsza roadmapa jest jedynym rejestrem kolejności, statusów i dowodów M0–M6. Issues służą wyłącznie konkretnym usterkom, blokadom lub wspólnym zależnościom. Status początkowy: NOT_VERIFIED (brak potwierdzenia pełnego odbioru, nie cofa wcześniejszego postępu). Przed pracą sprawdzić aktualne dowody i wymagane zgody. Nowe raporty w results/, kod analityczny w analysis/, oprogramowanie współdzielone u właściciela. Wymagania naukowe pozostają bez zmian. Następne zadanie: pierwszy niezweryfikowany dopuszczalny etap M0–M6; aktualizować checklistę, status i odnośnik do dowodu na exact SHA w tym samym PR.

## Zakres i bramki

**Publication track P08.** [Full proposal](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/papers/P08-edge-systems.md). [Methods](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/docs/methodology.md).

### Scope & dataset/instrumentation gate
One real compute node minimum; existing workstation/RPi5 optional; no human sample; use synthetic and licensed replay with no raw recordings committed.

### Implementation steps (each checkbox = 1 JRA; one ChatGPT agent execution)
- [ ] JRA-1: Implement replay and monotonic timing/profiling manifest
- [ ] JRA-2: Compare FIFO/latest-first bounded queue under load
- [ ] JRA-3: Run real-node dropout/CPU fallback benchmarks
- [ ] JRA-4: Quantify p95/p99 & reproducibility, write paper

### Acceptance / G0–G4 publication gates
p95/p99 measured real latency and deadline misses under queue/backpressure/fallback ablations, repeatable metadata and performance baseline.

**Required evidence:** dataset rights, frozen protocol, leakage-free split, baseline, ablations, effect sizes / uncertainty, reproducible code, scientific limitations, novelty review. Planned only; do not mark a stage complete because a paper outline exists. Prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) hardware, [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) data, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) platform, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) governance as applicable. Local prospective participation <=3 staff (prefer 0–1); public existing datasets may have more participants.

## M0

Status: PARTIAL (2026-12-14). Dowód częściowy: [kwalifikacja literatury, kodu i sprzętu](results/P08-evidence.md). Kontrprzykłady EDF/FIFO: w raporcie; kwalifikacja węzła i odbiór M0 nadal otwarte.

### Paper milestone P08-M0 · Feasibility, novelty and evidence audit
**Parent issue:** niniejsza roadmapa · **Protocol:** [study.md](study.md)
**Scope:** edge inference under deadlines, sensor faults and backpressure. **Prospective local participants:** benchmarks with replay, N=0; optional N=1 local stream.
**Priority:** P0 critical foundation.

**Objective:** Audit real-time multimodal scheduling and benchmarking novelty.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Review 2022–2026 sensor fusion edge latency, queueing and deadline scheduling methods
- [ ] Inventory already available Raspberry Pi 5 and workstation CPU/GPU, actual software versions
- [x] Define meaningful gap beyond simple FIFO/latest-frame without paid hardware/service (wkład replikacyjny, nie deklaracja nowego EDF; dowód w results/P08-evidence.md)
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`results/P08-evidence.md` and hardware feasibility matrix. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Strong contemporary scheduling baseline and a real physical benchmark node available.

### Dependencies
Common prerequisites: [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) event schema and replay, [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) sensor verification only for real-device demos.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M1

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

### Paper milestone P08-M1 · Pre-registered experimental protocol
**Parent issue:** niniejsza roadmapa · **Protocol:** [study.md](study.md)
**Scope:** edge inference under deadlines, sensor faults and backpressure. **Prospective local participants:** benchmarks with replay, N=0; optional N=1 local stream.
**Priority:** P0 critical foundation.

**Objective:** Freeze benchmark scenarios and deadline endpoints.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Choose a predeclared set of sensor rates, loads, queue depths, deadline thresholds and seeds
- [ ] Define end-to-end measured latency p50/p95/p99, deadline misses, loss and model-output freshness
- [ ] Specify timebase, reproducible cold/warm conditions and no synthetic-to-real latency conflation
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`study.md` and benchmark matrix. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Deadlines and hardware configurations fixed before algorithm comparison.

### Dependencies
Previous publication gate P08-M0 (tracked in this roadmap). Common prerequisites: [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) event schema and replay, [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) sensor verification only for real-device demos.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M2

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication:** niniejsza roadmapa. **Milestone:** P08-M2, reproducible data/instrument layer. **Depends on:** M1 (M1) and common [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)–[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) where relevant.

### Implementation (each checkbox a reviewable JRA)
- [ ] Implement deterministic synthetic/licensed data replay, timestamp/timebase normalization and queue telemetry
- [ ] Instrument p50/p95/p99 processing latency, missed deadlines, memory, loss and overload counters
- [ ] Include dropped, duplicated, reordered and delayed events with seedable fault injection; benchmark on an actual available machine
- [ ] Add user-run commands, reproducible QA and local tests to a focused PR

### Deliverables
Versioned code and test fixtures in `src/`, `tests/`, `configs/` or `apps/` and a results/QA design in `results/P08-data-qa.md`.

### Acceptance / go-no-go
Benchmark harness with traceable hardware/software versions and repeatable measured timestamps. Document provenance, measured (not assumed) sensor compatibility, time semantics and missingness. Only approved, licensed sources; N<=3 prospective staff; never commit sensitive raw signals. No paid dependencies. **Do not close with documentation alone where working software is required.**

## M3

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P08-M3 (frozen engineering baselines). **Prerequisite:** M2 (M2) and applicable [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19)/[Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) audit.

### Work units
- [ ] Run FIFO, latest-only, bounded queue and fixed batching on a physical node
- [ ] Instrument real p50/p95/p99 latency, memory, missed deadlines and queue loss under equal replay loads
- [ ] Archive software/hardware versions, seeds, warmup and repeated-run distributions
- [ ] Commit scripts, fixed splits/seeds and test logs in a reviewable PR

**Deliverables:** `results/P08-baselines.md`, `configs/` and reproducible evaluation code; keep large/personal/licensed data outside Git.

**Acceptance / gate:** Real timing measurements available; no synthetic-only latency claim. Each reported performance statistic must name its test unit, confidence interval method, and source. **No 'pass' based on an unrun training plan.**

## M4

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P08-M4 (original technical contribution). **Depends on:** M3 (frozen baseline), with applicable [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)–[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) gates.

### Reviewable JRA sub-units
- [ ] Implement bounded admission, stale-event dropping and quality-aware scheduling
- [ ] Add CPU-only fallback with watchdog and finite memory ceiling
- [ ] Quantify scheduler overhead and fairness against equal-load baselines
- [ ] Add deterministic unit/fault tests and implementation documentation; link PR and comparison to M3

**Deliverables:** method implementation in `src/` or `apps/`, `results/P08-method.md`, versioned configs and minimal synthetic test cases.

**Acceptance:** No unbounded queue; degraded behavior measurable and safe under overload. The distinct novelty claim must be backed by code and comparative engineering evidence. No paid service, no unlicensed device data, no raw volunteer recordings in Git.

## M5

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P08-M5 (validation, ablations and research gates). **Depends on:** M4 (M4), data/access/ethics gates [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)/[Issue 19](https://github.com/MatPomGit/arc-ai/issues/19)/[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) as applicable.

### Validation sub-units (independently verifiable JRA)
- [ ] Benchmark queue policies under overload, CPU/GPU fallback, restart and lost/delayed modalities
- [ ] Collect hardware CPU/RAM, p50/p95/p99, missed deadlines, output age and drops with repeats
- [ ] Check confidence intervals, overhead and cross-device transfer only where second node available
- [ ] Document frozen protocol deviations and verify test set was not used for iterative model choices
- [ ] Publish only safe aggregated tables/figures and reproducible test commands; cite exact code SHA

**Deliverables:** `results/P08-results.md` including statistical unit, confidence intervals, uncertainty, negative controls, ablations, counterexamples and literature comparison.

**Go/no-go:** At least one real physical node timing measured; distinguish actual vs synthetic timing and report null results. If evidence is insufficient, explicitly mark further collection/revision or a narrower nonclinical engineering claim, not fabricated performance.

## M6

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P08-M6 (submission-ready artifact, not a submission claim). **Depends on:** M5 (M5 evidence go) and unique contribution gate.

### Deliverables (JRA units)
- [ ] Report hardware/software versions and real p95/p99/deadline/queue ablation tables with units
- [ ] Provide replay benchmark and repeat scripts for one real physical node minimum
- [ ] Write IEEE manuscript and select target journal after current novelty/fit scan
- [ ] Freeze final main manuscript, sources/bibliography, tables/figures with axes and units, funding/data/AI-use disclosure as required
- [ ] Re-run code and tests independently from instructions; record exact version and protocol deviations
- [ ] Verify author contributions, target journal requirements and ethics/data governance; record submission DOI/ID **only if actually submitted**

**Location:** `main.tex` (or manuscript source directory), `results/P08-reproducibility.md`, `results/P08-evidence.md`.

**Acceptance:** Only real measurements treated as measured edge latency, not mock-replay inference. Close M6 only when G0–G4 evidence and journal-specific manuscript package have passed review; submission event is recorded separately if it takes place.

## Audyt metodologiczny M0/M1 (2026-12-13, PARTIAL)

Baza 6aab329637b434071901177c39d11097e32f0da6. Zachowano goodput na wszystkich zdarzeniach i pomiary rzeczywiste. Minimalna metoda: ograniczona kolejka, odrzucanie znanych nieważnych zdarzeń, usuwanie przeterminowanych i EDF wśród pozostałych (FIFO jako tie-break). Identyczna jakość wejścia i reguły ważności dla wszystkich ramion; nie przypisywać zysku EDF selekcji danych. Wspólny limit kolejki; porównanie główne z bounded FIFO na tym samym węźle i śladzie. Brak pomiaru sprzętowego oznacza wyłącznie dowód symulacyjny. Nie zmieniono istniejących dowodów, statusów etapów, historycznych źródeł ani zamrożenia. Następne: M0, kwalifikacja danych/sprzętu i odbiór decyzji; M1 po spełnieniu zależności.


## Ścieżka publikacyjna do zgłoszenia

M6 obejmuje wybór czasopisma i odbiór kompletnego pakietu po G0–G4; nie powtarzać tych prac.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Autor zatwierdza dokładną wersję i dokonuje faktycznego zgłoszenia; zapisać potwierdzenie redakcji, datę, ID, czasopismo i wersję. | M6 i G0–G4, BLOCKED |
