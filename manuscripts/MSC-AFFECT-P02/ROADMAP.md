# ROADMAP — MSC-AFFECT-P02

Plan skonsolidowany z treści Issues (2026-11-30). [Protokół](study.md), [manuskrypt](main.tex). Issues pozostają źródłem bieżących statusów i dowodów; poniższe checklisty są migawką zakresu, nie niezależną kolejką. Przed wykonaniem sprawdzić aktualne komentarze, PR i dowody. Status wykonania: NOT_VERIFIED; nie zamykać etapów na podstawie samego planu. Ścieżki nowych raportów przy manuskrypcie w results/; kod analityczny w analysis/, oprogramowanie współdzielone u właściciela. Historyczne odnośniki zachowane wyłącznie jako proweniencja, nie polecenie pracy w starym repozytorium. Wymagania naukowe nie zostały zatwierdzone na nowo. Następne zadanie: pierwsze nieukończone M0–M6 po sprawdzeniu zależności i zgód.

## Zakres i bramki · [#23](https://github.com/MatPomGit/arc-ai/issues/23)

**Publication track P02.** [Full proposal](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/papers/P02-robust-fusion.md). [Methods](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/docs/methodology.md).

### Scope & dataset/instrumentation gate
Confirm synchronized EEG/video and compatible labels from an actually licensed multimodal corpus BEFORE training.

### Implementation steps (each checkbox = 1 JRA; one ChatGPT agent execution)
- [ ] JRA-1: Audit access to paired EEG/video data
- [ ] JRA-2: Implement masked fusion and quality-weighted abstention
- [ ] JRA-3: Inject asynchronous dropout and compare strong baselines
- [ ] JRA-4: Reproduce and draft IEEE-style paper

### Acceptance / G0–G4 publication gates
Unimodal/naive vs quality-gated fusion, missingness/delay ablations, calibration/abstention and grouped uncertainty; go/no-go if streams unavailable.

**Required evidence:** dataset rights, frozen protocol, leakage-free split, baseline, ablations, effect sizes / uncertainty, reproducible code, scientific limitations, novelty review. Planned only; do not close issue because a paper outline exists. Prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) hardware, [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) data, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) platform, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) governance as applicable. Local prospective participation <=3 staff (prefer 0–1); public existing datasets may have more participants.

## M0 · [#29](https://github.com/MatPomGit/arc-ai/issues/29)

### Paper milestone P02-M0 · Feasibility, novelty and evidence audit
**Parent issue:** [Issue 23](https://github.com/MatPomGit/arc-ai/issues/23) · **Protocol:** [study.md](study.md)
**Scope:** calibrated multimodal affect inference with missing and asynchronous streams. **Prospective local participants:** licensed public synchronized data, N=0.
**Priority:** P0 critical foundation.

**Objective:** Prove feasibility of synchronized, licensed multimodal labels.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Review 2022–2026 fusion/uncertainty/selective-prediction literature
- [ ] Verify accessible paired streams (EEG+video or equivalent), actual sample clocks and aligned target annotations
- [ ] Assess alternatives if AMIGOS/MAHNOB-HCI modalities are unavailable
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`results/P02-evidence.md` and `results/P02-pairing-audit.md`. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Real legally available paired data and valid target timing confirmed; STOP if absent, do not substitute invented synchrony.

### Dependencies
Common prerequisites: [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) paired-data evidence mandatory; [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) event schema.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M1 · [#35](https://github.com/MatPomGit/arc-ai/issues/35)

### Paper milestone P02-M1 · Pre-registered experimental protocol
**Parent issue:** [Issue 23](https://github.com/MatPomGit/arc-ai/issues/23) · **Protocol:** [study.md](study.md)
**Scope:** calibrated multimodal affect inference with missing and asynchronous streams. **Prospective local participants:** licensed public synchronized data, N=0.
**Priority:** P0 critical foundation.

**Objective:** Pre-register missingness and abstention claims.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Freeze main CCC/RMSE or classification metric matching dataset labels
- [ ] Specify modality-split, subject-disjoint train/test and calibration held-out folds
- [ ] Define synthetic missing-at-random and structured sensor dropout, delay, skew and corrupted-input regimes
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`study.md` and corruption policy. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
No information from test set used to learn thresholds, calibration or missingness regimes.

### Dependencies
Previous publication gate P02-M0 (tracked in this paper's epic). Common prerequisites: [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) paired-data evidence mandatory; [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) event schema.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M2 · [#41](https://github.com/MatPomGit/arc-ai/issues/41)

### Paper milestone P02-M2 · Dataset, instrument and quality-assurance pipeline
**Parent issue:** [Issue 23](https://github.com/MatPomGit/arc-ai/issues/23) · **Protocol:** [study.md](study.md)
**Scope:** calibrated multimodal affect inference with missing and asynchronous streams. **Prospective local participants:** licensed public synchronized data, N=0.
**Priority:** P0 critical foundation.

**Objective:** Build aligned multimodal loader with quality masks.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Implement timestamp alignment with explicit windowing and missingness flags
- [ ] Retain provenance, intersensor offset estimates, dropped-window logs and separate train/cal/test splits
- [ ] Test mismatched labels, missing timestamps, off-by-one offsets and modality silencing
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
src/ multimodal loader and tests for fault-injected pairing. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Verified pairing and synchronization, with reproducible synthetic time-shift failures.

### Dependencies
Previous publication gate P02-M1 (tracked in this paper's epic). Common prerequisites: [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) paired-data evidence mandatory; [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) event schema.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

### Consolidation after issue creation
- [ ] Synchronization details: fail closed on missing paired timestamps/label timing; explicit clock drift, corrupt stream and no-peek QA.

Canonical M2 issue. Duplicate MatPomGit/arc-affective#35 closed; subsequent milestones refer to this issue.

## M3 · [#47](https://github.com/MatPomGit/arc-ai/issues/47)

**Publication epic:** [Issue 23](https://github.com/MatPomGit/arc-ai/issues/23). **Milestone:** P02-M3 (frozen engineering baselines). **Prerequisite:** [Issue 41](https://github.com/MatPomGit/arc-ai/issues/41) (M2) and applicable [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19)/#3 audit.

### Work units
- [ ] Train EEG-only and video-only baselines on exactly aligned paired examples
- [ ] Compare simple concatenation and feasible strong late-fusion model with matching train/test groups
- [ ] Report ECE/Brier or regression calibration, prediction risk/coverage and p95 inference latency
- [ ] Commit scripts, fixed splits/seeds and test logs in a reviewable PR

**Deliverables:** `results/P02-baselines.md`, `configs/` and reproducible evaluation code; keep large/personal/licensed data outside Git.

**Acceptance / gate:** Baseline groups, labels, windows and calibration folds identical; no unavailable paired modalities. Each reported performance statistic must name its test unit, confidence interval method, and source. **No 'pass' based on an unrun training plan.**

## M4 · [#53](https://github.com/MatPomGit/arc-ai/issues/53)

**Publication epic:** [Issue 23](https://github.com/MatPomGit/arc-ai/issues/23). **Milestone:** P02-M4 (original technical contribution). **Depends on:** [Issue 47](https://github.com/MatPomGit/arc-ai/issues/47) (frozen baseline), with applicable [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)–[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) gates.

### Reviewable JRA sub-units
- [ ] Implement sensor-quality masks and modality-specific uncertainty estimates
- [ ] Calibrate selective risk threshold exclusively on held-out validation folds
- [ ] Provide deterministic fallback for absent, late or contradictory modalities
- [ ] Add deterministic unit/fault tests and implementation documentation; link PR and comparison to M3

**Deliverables:** method implementation in `src/` or `apps/`, `results/P02-method.md`, versioned configs and minimal synthetic test cases.

**Acceptance:** All-zero available modalities abstain; model not silently confident under corruption. The distinct novelty claim must be backed by code and comparative engineering evidence. No paid service, no unlicensed device data, no raw volunteer recordings in Git.

## M5 · [#59](https://github.com/MatPomGit/arc-ai/issues/59)

**Publication epic:** [Issue 23](https://github.com/MatPomGit/arc-ai/issues/23). **Milestone:** P02-M5 (validation, ablations and research gates). **Depends on:** [Issue 53](https://github.com/MatPomGit/arc-ai/issues/53) (M4), data/access/ethics gates [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)/#2/#4 as applicable.

### Validation sub-units (independently verifiable JRA)
- [ ] Inject missingness, modality delay/clock skew, corruption and degraded stream quality
- [ ] Ablate quality masks, fusion, abstention, calibration and missingness training
- [ ] Report subject-grouped uncertainty, ECE/Brier, risk-coverage and p95 latency under failure
- [ ] Document frozen protocol deviations and verify test set was not used for iterative model choices
- [ ] Publish only safe aggregated tables/figures and reproducible test commands; cite exact code SHA

**Deliverables:** `results/P02-results.md` including statistical unit, confidence intervals, uncertainty, negative controls, ablations, counterexamples and literature comparison.

**Go/no-go:** Graceful degradation and explicit abstention demonstrated against paired baselines, no label/time leakage. If evidence is insufficient, explicitly mark further collection/revision or a narrower nonclinical engineering claim, not fabricated performance.

## M6 · [#65](https://github.com/MatPomGit/arc-ai/issues/65)

**Publication epic:** [Issue 23](https://github.com/MatPomGit/arc-ai/issues/23). **Milestone:** P02-M6 (submission-ready artifact, not a submission claim). **Depends on:** [Issue 59](https://github.com/MatPomGit/arc-ai/issues/59) (M5 evidence go) and unique contribution gate.

### Deliverables (JRA units)
- [ ] Prepare paired-data synchronization diagram and selective risk/coverage plots
- [ ] Document ablation of quality masks, clock alignment, failure injection and calibration
- [ ] Provide rights metadata and independently reproducible code, novelty/journal check
- [ ] Freeze final main manuscript, sources/bibliography, tables/figures with axes and units, funding/data/AI-use disclosure as required
- [ ] Re-run code and tests independently from instructions; record exact version and protocol deviations
- [ ] Verify author contributions, target journal requirements and ethics/data governance; record submission DOI/ID **only if actually submitted**

**Location:** `main.tex` (or manuscript source directory), `results/P02-reproducibility.md`, `results/P02-evidence.md`.

**Acceptance:** Claims limited to actual synchronized modalities and observed degradation. Close M6 only when G0–G4 evidence and journal-specific manuscript package have passed review; submission event is recorded separately if it takes place.
