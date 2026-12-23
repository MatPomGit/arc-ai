# ROADMAP — MSC-AFFECT-P06

Plan kanoniczny, 2026-12-01. [Protokół](study.md), [manuskrypt](main.tex). Niniejsza roadmapa jest jedynym rejestrem kolejności, statusów i dowodów M0–M6. Issues służą wyłącznie konkretnym usterkom, blokadom lub wspólnym zależnościom. Status początkowy: NOT_VERIFIED (brak potwierdzenia pełnego odbioru, nie cofa wcześniejszego postępu). Przed pracą sprawdzić aktualne dowody i wymagane zgody. Nowe raporty w results/, kod analityczny w analysis/, oprogramowanie współdzielone u właściciela. Wymagania naukowe pozostają bez zmian. Następne zadanie: pierwszy niezweryfikowany dopuszczalny etap M0–M6; aktualizować checklistę, status i odnośnik do dowodu na exact SHA w tym samym PR.

## Zakres i bramki

**Publication track P06.** [Full proposal](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/papers/P06-adaptive-game.md). [Methods](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/docs/methodology.md).

### Scope & dataset/instrumentation gate
Current prospective first phase (2026-12-13): synthetic quality-gated control; the historical N-of-1 crossover tasks below are preserved as a conditional, unactivated human alternative, not current authorization. No human recruitment; any new cohort requires a separately approved precision design and participant count rounded to 20.

### Historical human alternative (not current tasks; each checkbox = 1 JRA)
- [ ] JRA-1: Build game baseline and pre-defined game performance metrics
- [ ] JRA-2: Implement uncertainty gated controller and failsafe
- [ ] JRA-3: Run pre-registered randomized within-person blocks
- [ ] JRA-4: Analyze learning/washout and manuscript

### Historical human alternative acceptance (not current gates)
Compare fixed, performance-only, random and uncertainty-gated policies with learning/carryover controls; within-user effect only.

**Required evidence:** dataset rights, frozen protocol, leakage-free split, baseline, ablations, effect sizes / uncertainty, reproducible code, scientific limitations, novelty review. Planned only; do not mark a stage complete because a paper outline exists. Prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) hardware, [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) data, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) platform, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) governance as applicable. Local prospective participation <=3 staff (prefer 0–1); public existing datasets may have more participants.

## Current synthetic track M0–M6

The historical milestones below are retained for provenance only; their human tasks and participant counts are not current criteria. Current track uses the same M0–M6 identifiers: M0 contribution and synthetic response-model feasibility; M1 freeze paired seed design, loss, coverage of faults, precision and safety limits; M2 implement deterministic simulator with independent exogenous streams; M3 implement matched ungated, static and budget-matched random baselines; M4 implement bounded gated controller and fault tests; M5 run frozen independent synthetic scenarios and report paired scenario-level loss/uncertainty and failures; M6 reproduce and edit manuscript without human claims. Each stage requires actual evidence and previous-stage acceptance; no human acquisition or protocol freeze is authorized here. Next: M1 protocol preparation after integration; freeze requires separate authorization. M1–M6 remain NOT_VERIFIED.

**Current M0 evidence (2026-12-14):** [P06-evidence.md](results/P06-evidence.md), evidence commit `f7f8face2f9822f1983f99736f3793767a8f0081`. Targeted literature comparison, explicit synthetic response model, actuator bound proof and opposing gating counterexamples are documented. Conceptual GO for preparation only; E3 technical review PASS for the contribution and analytical feasibility, source/algebra review commit `3131365126b0aefacc7837ee77b00d71403374e2`; E4 reference-equation validation PASS (6930 exact transitions, 45 equilibrium identities, 2 opposing analytical witnesses), evidence commit `815ca6e318b02bf4950f7a18566cc4d87e349a74`. Synthetic M0 scientific acceptance: PASS (14.12.2026), based on the documented contribution, analytical feasibility and E4 reference tests reproduced at E7 (Python 3.13.5, 6930/45/2, maximum absolute equilibrium error 5.551115123125783e-17). CI run [49352859046](https://github.com/MatPomGit/arc-ai/actions/runs/49352859046) passed on reviewed evidence HEAD `14a8ed5ba94aab8182c143d614d31ef3e1753d01`; integration of this status update requires fresh CI. Historical human milestones remain inactive. No protocol freeze, benchmark, human research or publication authorization.

## Historical human track (inactive, not executable)

## M0

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

### Paper milestone P06-M0 · Feasibility, novelty and evidence audit
**Parent issue:** niniejsza roadmapa · **Protocol:** [study.md](study.md)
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

## M1

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

### Paper milestone P06-M1 · Pre-registered experimental protocol
**Parent issue:** niniejsza roadmapa · **Protocol:** [study.md](study.md)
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
Previous publication gate P06-M0 (tracked in this roadmap). Common prerequisites: [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) event pipeline, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) ethics, at least one reliable feature stream P03/P04/P05 (not a mandatory completed paper).

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M2

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication:** niniejsza roadmapa. **Milestone:** P06-M2, reproducible data/instrument layer. **Depends on:** M1 (M1) and common [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)–[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) where relevant.

### Implementation (each checkbox a reviewable JRA)
- [ ] Build an open locally runnable game with difficulty levels, errors, completion and reproducible task seeds
- [ ] Connect synthetic/approved derived features and record timestamps plus intervention decisions without Tobii gaze logs
- [ ] Test source disconnect, abstention and bound controller actions under synthetic player traces
- [ ] Add user-run commands, reproducible QA and local tests to a focused PR

### Deliverables
Versioned code and test fixtures in `src/`, `tests/`, `configs/` or `apps/` and a results/QA design in `results/P06-data-qa.md`.

### Acceptance / go-no-go
Instrumented local app and independent fixed-policy mode tested before any subject study. Document provenance, measured (not assumed) sensor compatibility, time semantics and missingness. Only approved, licensed sources; N<=3 prospective staff; never commit sensitive raw signals. No paid dependencies. **Do not close with documentation alone where working software is required.**

## M3

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P06-M3 (frozen engineering baselines). **Prerequisite:** M2 (M2) and applicable [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19)/[Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) audit.

### Work units
- [ ] Implement fixed difficulty, random equal-change and performance-only feedback controllers
- [ ] Replay identical seeded game scenarios and track completion/errors and intervention rates
- [ ] Validate bounded difficulty, fallback and comparable workloads for all policy baselines
- [ ] Commit scripts, fixed splits/seeds and test logs in a reviewable PR

**Deliverables:** `results/P06-baselines.md`, `configs/` and reproducible evaluation code; keep large/personal/licensed data outside Git.

**Acceptance / gate:** Controls fully instrumented and stable before the proposed affective policy. Each reported performance statistic must name its test unit, confidence interval method, and source. **No 'pass' based on an unrun training plan.**

## M4

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P06-M4 (original technical contribution). **Depends on:** M3 (frozen baseline), with applicable [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)–[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) gates.

### Reviewable JRA sub-units
- [ ] Implement uncertainty threshold, hysteresis and bounded control step
- [ ] Restrict adaptive policy to independently measured quality and permitted behavioral features
- [ ] Provide deterministic hold/fixed-mode fallback on loss of sensor or calibration
- [ ] Add deterministic unit/fault tests and implementation documentation; link PR and comparison to M3

**Deliverables:** method implementation in `src/` or `apps/`, `results/P06-method.md`, versioned configs and minimal synthetic test cases.

**Acceptance:** No uncontrolled oscillations; fixed baseline remains available. The distinct novelty claim must be backed by code and comparative engineering evidence. No paid service, no unlicensed device data, no raw volunteer recordings in Git.

## M5

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P06-M5 (validation, ablations and research gates). **Depends on:** M4 (M4), data/access/ethics gates [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)/[Issue 19](https://github.com/MatPomGit/arc-ai/issues/19)/[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) as applicable.

### Validation sub-units (independently verifiable JRA)
- [ ] Run approved randomized fixed/random/performance-only/gated conditions with washout tracking
- [ ] Ablate model confidence, hysteresis and feedback timing under simulated sensor missingness
- [ ] Report within-player policy effect, learning/carryover, completion/error and safety limits
- [ ] Document frozen protocol deviations and verify test set was not used for iterative model choices
- [ ] Publish only safe aggregated tables/figures and reproducible test commands; cite exact code SHA

**Deliverables:** `results/P06-results.md` including statistical unit, confidence intervals, uncertainty, negative controls, ablations, counterexamples and literature comparison.

**Go/no-go:** Measured within-person value over controls or negative result, no population superiority claim. If evidence is insufficient, explicitly mark further collection/revision or a narrower nonclinical engineering claim, not fabricated performance.

## M6

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P06-M6 (submission-ready artifact, not a submission claim). **Depends on:** M5 (M5 evidence go) and unique contribution gate.

### Deliverables (JRA units)
- [ ] Describe formal bounded controller/policy conditions and randomized N-of-1 gameplay schedule
- [ ] Report fixed/random/performance-only baselines, within-player effect and carryover/learning
- [ ] Release reproducible game/test harness and optional permitted aggregate features, journal-fit check
- [ ] Freeze final main manuscript, sources/bibliography, tables/figures with axes and units, funding/data/AI-use disclosure as required
- [ ] Re-run code and tests independently from instructions; record exact version and protocol deviations
- [ ] Verify author contributions, target journal requirements and ethics/data governance; record submission DOI/ID **only if actually submitted**

**Location:** `main.tex` (or manuscript source directory), `results/P06-reproducibility.md`, `results/P06-evidence.md`.

**Acceptance:** No population claim from one player and no unlicensed Tobii eye-data recording. Close M6 only when G0–G4 evidence and journal-specific manuscript package have passed review; submission event is recorded separately if it takes place.

## Audyt metodologiczny M0/M1 (2026-12-13, PARTIAL)

Baza 6aab329637b434071901177c39d11097e32f0da6. Wybrano ograniczony regulator krokowy z martwą strefą i wstrzymaniem aktualizacji przy niepewności. Najpierw wyłącznie symulacja: główny wynik to średnie bezwzględne odchylenie okienkowej skuteczności od ustalonego celu, porównanie z identycznym regulatorem bez bramki. Historyczny projekt N-of-1 pozostaje nieaktywowaną alternatywą; nowe badanie ludzi wymaga odrębnego projektu z liczebnością zaokrągloną do wielokrotności 20. Wskazówki dotyczące odrębności projektów jednoosobowych: CENT 2015, https://www.bmj.com/content/350/bmj.h1793. Nie jest to GO ani zatwierdzenie zmiany zakresu empirycznego; pierwotny harmonogram N-of-1 zachowano historycznie. Następne M0: ocena wykonalności modelu reakcji i decyzja o zakresie przed M1.

E4.0 (PR #89, E3-89-04): usunięto niespójny zakres i język sugerujący wyniki, oddzielono aktualne kamienie milowe symulacji od historycznej ścieżki N-of-1. M0/M1 PARTIAL w zakresie audytu, bez zmiany statusów odbioru.


## Ścieżka publikacyjna do zgłoszenia

M6 obejmuje wybór czasopisma i odbiór kompletnego pakietu po G0–G4; nie powtarzać tych prac. Zachować bieżący zakres symulacyjny; historyczna ścieżka N-of-1 wymaga odrębnej decyzji.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Autor zatwierdza dokładną wersję i dokonuje faktycznego zgłoszenia; zapisać potwierdzenie redakcji, datę, ID, czasopismo i wersję. | M6 i G0–G4, BLOCKED |

## Uzupełnienie M0/M1 (2026-12-23, PARTIAL)
Model pomiaru, formalny warunek wstrzymania, 30 przykładów ścisłych oraz plan rozłącznych trajektorii: [main.tex](main.tex), [dowód](results/local-gate.md). To nie jest eksperyment H1 ani gotowy regulator. W M5/M6 historyczne zadania N-of-1 nie są aktualne bez odrębnej zgody; obowiązuje syntetyczny kontrast parowany. Statusy bez zmian. Następny krok: odbiór M0, kwalifikacja i zamrożenie M1.
