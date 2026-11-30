# ROADMAP — MSC-AFFECT-P06

Plan skonsolidowany z treści Issues (2026-11-30). [Protokół](study.md), [manuskrypt](main.tex). Issues pozostają źródłem bieżących statusów i dowodów; poniższe checklisty są migawką zakresu, nie niezależną kolejką. Przed wykonaniem sprawdzić aktualne komentarze, PR i dowody. Status wykonania: NOT_VERIFIED; nie zamykać etapów na podstawie samego planu. Ścieżki nowych raportów przy manuskrypcie w results/; kod analityczny w analysis/, oprogramowanie współdzielone u właściciela. Historyczne odnośniki zachowane wyłącznie jako proweniencja, nie polecenie pracy w starym repozytorium. Wymagania naukowe nie zostały zatwierdzone na nowo. Następne zadanie: pierwsze nieukończone M0–M6 po sprawdzeniu zależności i zgód.

## Zakres i bramki · [#26](https://github.com/MatPomGit/arc-ai/issues/26)

**Publication track P06.** [Full proposal](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/papers/P06-adaptive-game.md). [Methods](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/docs/methodology.md).

### Scope & dataset/instrumentation gate
Open game, quality-gated difficulty control, N=1 randomised cross-over; physiological inference optional, fallback to behavioral sensors.

### Implementation steps (each checkbox = 1 JRA; one ChatGPT agent execution)
- [ ] JRA-1: Build game baseline and pre-defined game performance metrics
- [ ] JRA-2: Implement uncertainty gated controller and failsafe
- [ ] JRA-3: Run pre-registered randomized within-person blocks
- [ ] JRA-4: Analyze learning/washout and manuscript

### Acceptance / G0–G4 publication gates
Compare fixed, performance-only, random and uncertainty-gated policies with learning/carryover controls; within-user effect only.

**Required evidence:** dataset rights, frozen protocol, leakage-free split, baseline, ablations, effect sizes / uncertainty, reproducible code, scientific limitations, novelty review. Planned only; do not close issue because a paper outline exists. Prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) hardware, [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) data, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) platform, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) governance as applicable. Local prospective participation <=3 staff (prefer 0–1); public existing datasets may have more participants.

## M0 · [#32](https://github.com/MatPomGit/arc-ai/issues/32)

### Paper milestone P06-M0 · Feasibility, novelty and evidence audit
**Parent issue:** [Issue 26](https://github.com/MatPomGit/arc-ai/issues/26) · **Protocol:** [study.md](study.md)
**Scope:** uncertainty-gated game difficulty controller with N-of-1 randomized comparison. **Prospective local participants:** N=1 repeated randomized blocks, optional up to 3 staff.
**Priority:** P0 critical foundation.

**Objective:** Review adaptive difficulty and affective game control novelty.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Compare dynamic difficulty adjustment, RL, PID and uncertainty-triggered policies
- [ ] Select game system with transparent local license and no new paid services
- [ ] Confirm measurable outcome distinguishable from training performance and no clinical claim
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`results/P06-evidence.md` and game feasibility decision. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Unique contribution is uncertainty-gated controller not generic adaptive difficulty.

### Dependencies
Common prerequisites: [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) event pipeline, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) ethics, at least one reliable feature stream P03/P04/P05 (not a mandatory completed paper).

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M1 · [#38](https://github.com/MatPomGit/arc-ai/issues/38)

### Paper milestone P06-M1 · Pre-registered experimental protocol
**Parent issue:** [Issue 26](https://github.com/MatPomGit/arc-ai/issues/26) · **Protocol:** [study.md](study.md)
**Scope:** uncertainty-gated game difficulty controller with N-of-1 randomized comparison. **Prospective local participants:** N=1 repeated randomized blocks, optional up to 3 staff.
**Priority:** P0 critical foundation.

**Objective:** Pre-register crossover and controller stability endpoints.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Specify player-level randomized block sequence, fixed task difficulty levels and learning/washout controls
- [ ] Freeze primary completion/error/challenge deviation and stability limits; self-report secondary
- [ ] Define quality threshold, no-signal behavior and abort rules without tuning on test blocks
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`study.md` and policy spec. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Random assignment and no leakage from evaluation outcome to control training.

### Dependencies
Previous publication gate P06-M0 (tracked in this paper's epic). Common prerequisites: [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) event pipeline, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) ethics, at least one reliable feature stream P03/P04/P05 (not a mandatory completed paper).

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M2 · [#44](https://github.com/MatPomGit/arc-ai/issues/44)

**Publication:** [Issue 26](https://github.com/MatPomGit/arc-ai/issues/26). **Milestone:** P06-M2, reproducible data/instrument layer. **Depends on:** [Issue 38](https://github.com/MatPomGit/arc-ai/issues/38) (M1) and common [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)–[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) where relevant.

### Implementation (each checkbox a reviewable JRA)
- [ ] Build an open locally runnable game with difficulty levels, errors, completion and reproducible task seeds
- [ ] Connect synthetic/approved derived features and record timestamps plus intervention decisions without Tobii gaze logs
- [ ] Test source disconnect, abstention and bound controller actions under synthetic player traces
- [ ] Add user-run commands, reproducible QA and local tests to a focused PR

### Deliverables
Versioned code and test fixtures in `src/`, `tests/`, `configs/` or `apps/` and a results/QA design in `results/P06-data-qa.md`.

### Acceptance / go-no-go
Instrumented local app and independent fixed-policy mode tested before any subject study. Document provenance, measured (not assumed) sensor compatibility, time semantics and missingness. Only approved, licensed sources; N<=3 prospective staff; never commit sensitive raw signals. No paid dependencies. **Do not close with documentation alone where working software is required.**

## M3 · [#50](https://github.com/MatPomGit/arc-ai/issues/50)

**Publication epic:** [Issue 26](https://github.com/MatPomGit/arc-ai/issues/26). **Milestone:** P06-M3 (frozen engineering baselines). **Prerequisite:** [Issue 44](https://github.com/MatPomGit/arc-ai/issues/44) (M2) and applicable [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19)/#3 audit.

### Work units
- [ ] Implement fixed difficulty, random equal-change and performance-only feedback controllers
- [ ] Replay identical seeded game scenarios and track completion/errors and intervention rates
- [ ] Validate bounded difficulty, fallback and comparable workloads for all policy baselines
- [ ] Commit scripts, fixed splits/seeds and test logs in a reviewable PR

**Deliverables:** `results/P06-baselines.md`, `configs/` and reproducible evaluation code; keep large/personal/licensed data outside Git.

**Acceptance / gate:** Controls fully instrumented and stable before the proposed affective policy. Each reported performance statistic must name its test unit, confidence interval method, and source. **No 'pass' based on an unrun training plan.**

## M4 · [#56](https://github.com/MatPomGit/arc-ai/issues/56)

**Publication epic:** [Issue 26](https://github.com/MatPomGit/arc-ai/issues/26). **Milestone:** P06-M4 (original technical contribution). **Depends on:** [Issue 50](https://github.com/MatPomGit/arc-ai/issues/50) (frozen baseline), with applicable [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)–[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) gates.

### Reviewable JRA sub-units
- [ ] Implement uncertainty threshold, hysteresis and bounded control step
- [ ] Restrict adaptive policy to independently measured quality and permitted behavioral features
- [ ] Provide deterministic hold/fixed-mode fallback on loss of sensor or calibration
- [ ] Add deterministic unit/fault tests and implementation documentation; link PR and comparison to M3

**Deliverables:** method implementation in `src/` or `apps/`, `results/P06-method.md`, versioned configs and minimal synthetic test cases.

**Acceptance:** No uncontrolled oscillations; fixed baseline remains available. The distinct novelty claim must be backed by code and comparative engineering evidence. No paid service, no unlicensed device data, no raw volunteer recordings in Git.

## M5 · [#62](https://github.com/MatPomGit/arc-ai/issues/62)

**Publication epic:** [Issue 26](https://github.com/MatPomGit/arc-ai/issues/26). **Milestone:** P06-M5 (validation, ablations and research gates). **Depends on:** [Issue 56](https://github.com/MatPomGit/arc-ai/issues/56) (M4), data/access/ethics gates [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)/#2/#4 as applicable.

### Validation sub-units (independently verifiable JRA)
- [ ] Run approved randomized fixed/random/performance-only/gated conditions with washout tracking
- [ ] Ablate model confidence, hysteresis and feedback timing under simulated sensor missingness
- [ ] Report within-player policy effect, learning/carryover, completion/error and safety limits
- [ ] Document frozen protocol deviations and verify test set was not used for iterative model choices
- [ ] Publish only safe aggregated tables/figures and reproducible test commands; cite exact code SHA

**Deliverables:** `results/P06-results.md` including statistical unit, confidence intervals, uncertainty, negative controls, ablations, counterexamples and literature comparison.

**Go/no-go:** Measured within-person value over controls or negative result, no population superiority claim. If evidence is insufficient, explicitly mark further collection/revision or a narrower nonclinical engineering claim, not fabricated performance.

## M6 · [#68](https://github.com/MatPomGit/arc-ai/issues/68)

**Publication epic:** [Issue 26](https://github.com/MatPomGit/arc-ai/issues/26). **Milestone:** P06-M6 (submission-ready artifact, not a submission claim). **Depends on:** [Issue 62](https://github.com/MatPomGit/arc-ai/issues/62) (M5 evidence go) and unique contribution gate.

### Deliverables (JRA units)
- [ ] Describe formal bounded controller/policy conditions and randomized N-of-1 gameplay schedule
- [ ] Report fixed/random/performance-only baselines, within-player effect and carryover/learning
- [ ] Release reproducible game/test harness and optional permitted aggregate features, journal-fit check
- [ ] Freeze final main manuscript, sources/bibliography, tables/figures with axes and units, funding/data/AI-use disclosure as required
- [ ] Re-run code and tests independently from instructions; record exact version and protocol deviations
- [ ] Verify author contributions, target journal requirements and ethics/data governance; record submission DOI/ID **only if actually submitted**

**Location:** `main.tex` (or manuscript source directory), `results/P06-reproducibility.md`, `results/P06-evidence.md`.

**Acceptance:** No population claim from one player and no unlicensed Tobii eye-data recording. Close M6 only when G0–G4 evidence and journal-specific manuscript package have passed review; submission event is recorded separately if it takes place.
