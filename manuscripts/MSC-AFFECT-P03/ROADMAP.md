# ROADMAP — MSC-AFFECT-P03

Plan skonsolidowany z treści Issues (2026-11-30). [Protokół](study.md), [manuskrypt](main.tex). Issues pozostają źródłem bieżących statusów i dowodów; poniższe checklisty są migawką zakresu, nie niezależną kolejką. Przed wykonaniem sprawdzić aktualne komentarze, PR i dowody. Status wykonania: NOT_VERIFIED; nie zamykać etapów na podstawie samego planu. Ścieżki nowych raportów przy manuskrypcie w results/; kod analityczny w analysis/, oprogramowanie współdzielone u właściciela. Historyczne odnośniki zachowane wyłącznie jako proweniencja, nie polecenie pracy w starym repozytorium. Wymagania naukowe nie zostały zatwierdzone na nowo. Następne zadanie: pierwsze nieukończone M0–M6 po sprawdzeniu zależności i zgód.

## Zakres i bramki · [#24](https://github.com/MatPomGit/arc-ai/issues/24)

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

**Required evidence:** dataset rights, frozen protocol, leakage-free split, baseline, ablations, effect sizes / uncertainty, reproducible code, scientific limitations, novelty review. Planned only; do not close issue because a paper outline exists. Prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) hardware, [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) data, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) platform, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) governance as applicable. Local prospective participation <=3 staff (prefer 0–1); public existing datasets may have more participants.

## M0 · [#30](https://github.com/MatPomGit/arc-ai/issues/30)

### Paper milestone P03-M0 · Feasibility, novelty and evidence audit
**Parent issue:** [Issue 24](https://github.com/MatPomGit/arc-ai/issues/24) · **Protocol:** [study.md](study.md)
**Scope:** N-of-1 temporal workload proxy and label-efficient drift adaptation. **Prospective local participants:** N=1 preferred; maximum 3 university staff.
**Priority:** P0 critical foundation.

**Objective:** Identify operational workload proxy and documented longitudinal gap.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Audit longitudinal personalization/concept-drift literature including practice effects
- [ ] Choose strictly local webcam/Leap proxies; Muse raw streams only if approved and available
- [ ] Distinguish task difficulty, self-report and behavior rather than assuming latent workload truth
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`results/P03-evidence.md` plus consent/access decision. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Feasible unlicensed fallback without EEG and nonclinical claim scope.

### Dependencies
Common prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) webcam/Leap availability, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) timing, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) ethics clearance.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M1 · [#36](https://github.com/MatPomGit/arc-ai/issues/36)

### Paper milestone P03-M1 · Pre-registered experimental protocol
**Parent issue:** [Issue 24](https://github.com/MatPomGit/arc-ai/issues/24) · **Protocol:** [study.md](study.md)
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
Previous publication gate P03-M0 (tracked in this paper's epic). Common prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) webcam/Leap availability, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) timing, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) ethics clearance.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M2 · [#42](https://github.com/MatPomGit/arc-ai/issues/42)

### Paper milestone P03-M2 · Dataset, instrument and quality-assurance pipeline
**Parent issue:** [Issue 24](https://github.com/MatPomGit/arc-ai/issues/24) · **Protocol:** [study.md](study.md)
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
Previous publication gate P03-M1 (tracked in this paper's epic). Common prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) webcam/Leap availability, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) timing, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) ethics clearance.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

### Consolidation after issue creation
- [ ] Longitudinal acquisition details: webcam/Leap privacy-safe derived events, practice-order metadata, session QC, and consent withdrawal.

Canonical M2 issue. Duplicate MatPomGit/arc-affective#36 closed; subsequent milestones refer to this issue.

## M3 · [#48](https://github.com/MatPomGit/arc-ai/issues/48)

**Publication epic:** [Issue 24](https://github.com/MatPomGit/arc-ai/issues/24). **Milestone:** P03-M3 (frozen engineering baselines). **Prerequisite:** [Issue 42](https://github.com/MatPomGit/arc-ai/issues/42) (M2) and applicable [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19)/#3 audit.

### Work units
- [ ] Implement fixed, majority and simple workload-proxy models evaluated on future sessions
- [ ] Add label-budget-matched periodic recalibration baseline with strict no-peek sequential splits
- [ ] Report session/day-level residuals, practice effects, false drift alerts and interval uncertainty
- [ ] Commit scripts, fixed splits/seeds and test logs in a reviewable PR

**Deliverables:** `results/P03-baselines.md`, `configs/` and reproducible evaluation code; keep large/personal/licensed data outside Git.

**Acceptance / gate:** Strong nonadaptive comparator with valid repeated-session sampling, no pseudoreplication. Each reported performance statistic must name its test unit, confidence interval method, and source. **No 'pass' based on an unrun training plan.**

## M4 · [#54](https://github.com/MatPomGit/arc-ai/issues/54)

**Publication epic:** [Issue 24](https://github.com/MatPomGit/arc-ai/issues/24). **Milestone:** P03-M4 (original technical contribution). **Depends on:** [Issue 48](https://github.com/MatPomGit/arc-ai/issues/48) (frozen baseline), with applicable [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)–[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) gates.

### Reviewable JRA sub-units
- [ ] Implement sequential drift alarm with fixed alerting threshold based on prior data
- [ ] Add bounded label budget and optional active recalibration triggers
- [ ] Track adaptation decisions with chronological logs and regression tests
- [ ] Add deterministic unit/fault tests and implementation documentation; link PR and comparison to M3

**Deliverables:** method implementation in `src/` or `apps/`, `results/P03-method.md`, versioned configs and minimal synthetic test cases.

**Acceptance:** Drift responses cannot use future test labels; label budget equals baseline. The distinct novelty claim must be backed by code and comparative engineering evidence. No paid service, no unlicensed device data, no raw volunteer recordings in Git.

## M5 · [#60](https://github.com/MatPomGit/arc-ai/issues/60)

**Publication epic:** [Issue 24](https://github.com/MatPomGit/arc-ai/issues/24). **Milestone:** P03-M5 (validation, ablations and research gates). **Depends on:** [Issue 54](https://github.com/MatPomGit/arc-ai/issues/54) (M4), data/access/ethics gates [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)/#2/#4 as applicable.

### Validation sub-units (independently verifiable JRA)
- [ ] Conduct only institutionally approved, pre-registered task sessions with randomized condition order
- [ ] Test chronological drift recovery, matched label budget, practice/time-of-day controls and sensor loss
- [ ] Evaluate per-day/session uncertainty, negative controls and false drift alarms
- [ ] Document frozen protocol deviations and verify test set was not used for iterative model choices
- [ ] Publish only safe aggregated tables/figures and reproducible test commands; cite exact code SHA

**Deliverables:** `results/P03-results.md` including statistical unit, confidence intervals, uncertainty, negative controls, ablations, counterexamples and literature comparison.

**Go/no-go:** Within-person improvement or bounded negative result documented; no generalization from one person. If evidence is insufficient, explicitly mark further collection/revision or a narrower nonclinical engineering claim, not fabricated performance.

## M6 · [#66](https://github.com/MatPomGit/arc-ai/issues/66)

**Publication epic:** [Issue 24](https://github.com/MatPomGit/arc-ai/issues/24). **Milestone:** P03-M6 (submission-ready artifact, not a submission claim). **Depends on:** [Issue 60](https://github.com/MatPomGit/arc-ai/issues/60) (M5 evidence go) and unique contribution gate.

### Deliverables (JRA units)
- [ ] Report prospective randomized repeated-day design and chronological split transparently
- [ ] Include learning, practice, time-of-day confounds, label budget and negative findings
- [ ] Prepare reproducible non-identifying scripts/summary, journal fit and consent/privacy statement
- [ ] Freeze final main manuscript, sources/bibliography, tables/figures with axes and units, funding/data/AI-use disclosure as required
- [ ] Re-run code and tests independently from instructions; record exact version and protocol deviations
- [ ] Verify author contributions, target journal requirements and ethics/data governance; record submission DOI/ID **only if actually submitted**

**Location:** `main.tex` (or manuscript source directory), `results/P03-reproducibility.md`, `results/P03-evidence.md`.

**Acceptance:** No claim of between-person or diagnostic validity. Close M6 only when G0–G4 evidence and journal-specific manuscript package have passed review; submission event is recorded separately if it takes place.
