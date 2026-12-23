# ROADMAP — MSC-AFFECT-P03

Plan kanoniczny, 2026-12-01. [Protokół](study.md), [manuskrypt](main.tex). Niniejsza roadmapa jest jedynym rejestrem kolejności, statusów i dowodów M0–M6. Issues służą wyłącznie konkretnym usterkom, blokadom lub wspólnym zależnościom. Status początkowy: NOT_VERIFIED (brak potwierdzenia pełnego odbioru, nie cofa wcześniejszego postępu). Przed pracą sprawdzić aktualne dowody i wymagane zgody. Nowe raporty w results/, kod analityczny w analysis/, oprogramowanie współdzielone u właściciela. Wymagania naukowe pozostają bez zmian. Następne zadanie: pierwszy niezweryfikowany dopuszczalny etap M0–M6; aktualizować checklistę, status i odnośnik do dowodu na exact SHA w tym samym PR.

## Zakres i bramki

**Publication track P03.** [Full proposal](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/papers/P03-personal-drift.md). [Methods](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/docs/methodology.md).

### Scope & dataset/instrumentation gate
N=1 default, N<=3 staff; webcam/Leap minimal baseline, optional legally licensed Muse; use day-held-out evaluation and experimental task labels distinct from latent cognitive state.

### Implementation steps (each checkbox = 1 JRA; one ChatGPT agent execution)
- [ ] JRA-1: Pre-register n-back or Stroop-like repeated sessions and approval
- [ ] JRA-2: Develop metadata and session pipeline
- [ ] JRA-3: Run day-balanced randomized self-study
- [ ] JRA-4: Compare drift/recalibration baselines and manuscript

### Acceptance / G0–G4 publication gates
Demonstrate within-person adaptation vs equal-label retrain and fixed model, session-level uncertainty; no population generalization.

**Required evidence:** dataset rights, frozen protocol, leakage-free split, baseline, ablations, effect sizes / uncertainty, reproducible code, scientific limitations, novelty review. Planned only; do not mark a stage complete because a paper outline exists. Prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) hardware, [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) data, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) platform, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) governance as applicable. Local prospective participation <=3 staff (prefer 0–1); public existing datasets may have more participants.

## M0

Status: NOT_VERIFIED (częściowe dowody 2026-12-14). [Raport P03-M0](results/P03-evidence.md), commit `787ef8826fcaa07c7d7971dcf91276f9fbf7dcb9`: przegląd 5/5 alternatyw zakończony. MobileStress (4 sesje, CC BY-NC 4.0) pierwszy wybór warunkowy; brak potwierdzenia dni, dostępu do bezpiecznych agregatów i kompletności etykiet. COG-BCI tylko ograniczona analiza jednej aktualizacji, bez identyfikacji efektu czasu wyzwolenia. Kontrakt COG-BCI 7/7 PASS z poprzedniego przebiegu, bez zmian. Badania odroczone do kwalifikacji danych i autoryzacji; nie ponawiać wyszukiwania bez nowych przesłanek.

### Paper milestone P03-M0 · Feasibility, novelty and evidence audit
**Parent issue:** niniejsza roadmapa · **Protocol:** [study.md](study.md)
**Scope:** N-of-1 temporal workload proxy and label-efficient drift adaptation. **Prospective local participants:** N=1 preferred; maximum 3 university staff.
**Priority:** P0 critical foundation.

**Objective:** Identify operational workload proxy and documented longitudinal gap.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Audit longitudinal personalization/concept-drift literature including practice effects
- [ ] Choose strictly local webcam/Leap proxies; Muse raw streams only if approved and available
- [x] Distinguish task difficulty, self-report and behavior rather than assuming latent workload truth ([dowód](results/P03-evidence.md))
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`results/P03-evidence.md` plus consent/access decision. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Feasible unlicensed fallback without EEG and nonclinical claim scope.

### Dependencies
Common prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) webcam/Leap availability, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) timing, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) ethics clearance.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M1

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

### Paper milestone P03-M1 · Pre-registered experimental protocol
**Parent issue:** niniejsza roadmapa · **Protocol:** [study.md](study.md)
**Scope:** N-of-1 temporal workload proxy and label-efficient drift adaptation. **Prospective local participants:** N=1 preferred; maximum 3 university staff.
**Priority:** P0 critical foundation.

**Objective:** Pre-register repeated-session randomization and re-training budget.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Define many-day N=1 task schedule with randomized block order and predeclared washout
- [ ] Choose prospective subject-specific labels, task conditions, self-report and primary forecast error
- [ ] Fix chronological forward splits, label budgets, drift alarm rules and practice-effect covariates
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`study.md` and analysis plan. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Within-day and future-session test data never influence model calibration.

### Dependencies
Previous publication gate P03-M0 (tracked in this roadmap). Common prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) webcam/Leap availability, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) timing, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) ethics clearance.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M2

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

### Paper milestone P03-M2 · Dataset, instrument and quality-assurance pipeline
**Parent issue:** niniejsza roadmapa · **Protocol:** [study.md](study.md)
**Scope:** N-of-1 temporal workload proxy and label-efficient drift adaptation. **Prospective local participants:** N=1 preferred; maximum 3 university staff.
**Priority:** P0 critical foundation.

**Objective:** Implement private longitudinal measurement workflow.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Implement timestamps, session IDs, task markers and webcam/Leap feature capture without image retention
- [ ] Add non-sensitive participant/session metadata and quality/packet-loss reporting
- [ ] Test pauses, device disconnect, consent withdrawal and date/time handling
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
src/ workflow and local-only run records (not committed). Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Repeatable trial procedure with quality metrics and review before human collection.

### Dependencies
Previous publication gate P03-M1 (tracked in this roadmap). Common prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) webcam/Leap availability, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) timing, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) ethics clearance.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

### Consolidation after issue creation
- [ ] Longitudinal acquisition details: webcam/Leap privacy-safe derived events, practice-order metadata, session QC, and consent withdrawal.

Canonical M2 stage; subsequent milestones refer to M2.

## M3

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P03-M3 (frozen engineering baselines). **Prerequisite:** M2 (M2) and applicable [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19)/[Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) audit.

### Work units
- [ ] Implement fixed, majority and simple workload-proxy models evaluated on future sessions
- [ ] Add label-budget-matched periodic recalibration baseline with strict no-peek sequential splits
- [ ] Report session/day-level residuals, practice effects, false drift alerts and interval uncertainty
- [ ] Commit scripts, fixed splits/seeds and test logs in a reviewable PR

**Deliverables:** `results/P03-baselines.md`, `configs/` and reproducible evaluation code; keep large/personal/licensed data outside Git.

**Acceptance / gate:** Strong nonadaptive comparator with valid repeated-session sampling, no pseudoreplication. Each reported performance statistic must name its test unit, confidence interval method, and source. **No 'pass' based on an unrun training plan.**

## M4

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P03-M4 (original technical contribution). **Depends on:** M3 (frozen baseline), with applicable [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)–[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) gates.

### Reviewable JRA sub-units
- [ ] Implement sequential drift alarm with fixed alerting threshold based on prior data
- [ ] Add bounded label budget and optional active recalibration triggers
- [ ] Track adaptation decisions with chronological logs and regression tests
- [ ] Add deterministic unit/fault tests and implementation documentation; link PR and comparison to M3

**Deliverables:** method implementation in `src/` or `apps/`, `results/P03-method.md`, versioned configs and minimal synthetic test cases.

**Acceptance:** Drift responses cannot use future test labels; label budget equals baseline. The distinct novelty claim must be backed by code and comparative engineering evidence. No paid service, no unlicensed device data, no raw volunteer recordings in Git.

## M5

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P03-M5 (validation, ablations and research gates). **Depends on:** M4 (M4), data/access/ethics gates [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)/[Issue 19](https://github.com/MatPomGit/arc-ai/issues/19)/[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) as applicable.

### Validation sub-units (independently verifiable JRA)
- [ ] Conduct only institutionally approved, pre-registered task sessions with randomized condition order
- [ ] Test chronological drift recovery, matched label budget, practice/time-of-day controls and sensor loss
- [ ] Evaluate per-day/session uncertainty, negative controls and false drift alarms
- [ ] Document frozen protocol deviations and verify test set was not used for iterative model choices
- [ ] Publish only safe aggregated tables/figures and reproducible test commands; cite exact code SHA

**Deliverables:** `results/P03-results.md` including statistical unit, confidence intervals, uncertainty, negative controls, ablations, counterexamples and literature comparison.

**Go/no-go:** Within-person improvement or bounded negative result documented; no generalization from one person. If evidence is insufficient, explicitly mark further collection/revision or a narrower nonclinical engineering claim, not fabricated performance.

## M6

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P03-M6 (submission-ready artifact, not a submission claim). **Depends on:** M5 (M5 evidence go) and unique contribution gate.

### Deliverables (JRA units)
- [ ] Report prospective randomized repeated-day design and chronological split transparently
- [ ] Include learning, practice, time-of-day confounds, label budget and negative findings
- [ ] Prepare reproducible non-identifying scripts/summary, journal fit and consent/privacy statement
- [ ] Freeze final main manuscript, sources/bibliography, tables/figures with axes and units, funding/data/AI-use disclosure as required
- [ ] Re-run code and tests independently from instructions; record exact version and protocol deviations
- [ ] Verify author contributions, target journal requirements and ethics/data governance; record submission DOI/ID **only if actually submitted**

**Location:** `main.tex` (or manuscript source directory), `results/P03-reproducibility.md`, `results/P03-evidence.md`.

**Acceptance:** No claim of between-person or diagnostic validity. Close M6 only when G0–G4 evidence and journal-specific manuscript package have passed review; submission event is recorded separately if it takes place.

## Audyt metodologiczny M0/M1 (2026-12-13, PARTIAL)

Baza: 7bf885bed1d119144d2267c223d0ecb37ba0890b. Wybrano ridge i prosty detektor dryfu, porównanie z okresową aktualizacją przy identycznym budżecie etykiet. Wynik główny: MAE w predykcji chronologicznej, agregowane w osobie. Najpierw legalne dane wtórne; historyczne N=1–3 nie stanowi próby populacyjnej ani zgody na rekrutację. Nowa próba wymaga osobnego projektu z N zaokrąglonym do 20. Punkt odniesienia: Gama et al. (2014), concept drift adaptation, https://researchportal.ip-paris.fr/en/publications/a-survey-on-concept-drift-adaptation/. Wdrożono spójne rozstrzygnięcie w study.md, study.yaml i main.tex. Nie potwierdzono kompletności literatury, danych, licencji, mocy ani wykonania benchmarku. Następne: M0, kwalifikacja źródeł i odbiór decyzji; M1 po spełnieniu zależności. Nie zmieniono statusów etapów.


## Uzupełnienie manuskryptu (2026-12-23, M0 częściowo)

[Manuskrypt 0.1.2](main.tex): konkretna alokacja etykiet, porównanie chronologiczne, identyfikowalność i dowody pełnotekstowe w [raporcie M0](results/P03-evidence.md). [Rachunek 54 przypadków](analysis/p03_timing_cases.py) nie stanowi benchmarku. Bez zmian statusów G0–G4 i M0–M6. Następne: potwierdzenie praw, odrębnych sesji i kluczy bezpiecznych agregatów MobileStress.

## Ścieżka publikacyjna do zgłoszenia

M6 obejmuje wybór czasopisma i odbiór kompletnego pakietu po G0–G4; nie powtarzać tych prac.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Autor zatwierdza dokładną wersję i dokonuje faktycznego zgłoszenia; zapisać potwierdzenie redakcji, datę, ID, czasopismo i wersję. | M6 i G0–G4, BLOCKED |
