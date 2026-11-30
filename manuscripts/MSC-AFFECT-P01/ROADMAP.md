# ROADMAP — MSC-AFFECT-P01

Plan skonsolidowany z treści Issues (2026-11-30). [Protokół](study.md), [manuskrypt](main.tex). Issues pozostają źródłem bieżących statusów i dowodów; poniższe checklisty są migawką zakresu, nie niezależną kolejką. Przed wykonaniem sprawdzić aktualne komentarze, PR i dowody. Status wykonania: NOT_VERIFIED; nie zamykać etapów na podstawie samego planu. Ścieżki nowych raportów przy manuskrypcie w results/; kod analityczny w analysis/, oprogramowanie współdzielone u właściciela. Historyczne odnośniki zachowane wyłącznie jako proweniencja, nie polecenie pracy w starym repozytorium. Wymagania naukowe nie zostały zatwierdzone na nowo. Następne zadanie: pierwsze nieukończone M0–M6 po sprawdzeniu zależności i zgód.

## Zakres i bramki · [#22](https://github.com/MatPomGit/arc-ai/issues/22)

**Publication track P01.** [Full proposal](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/papers/P01-low-channel-transfer.md). [Methods](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/docs/methodology.md).

### Scope & dataset/instrumentation gate
DEAP, DREAMER and AMIGOS access verified; evaluate grouped LOSO, channel sparseness and corpus shift; never imply Muse-equivalent electrode positions.

### Implementation steps (each checkbox = 1 JRA; one ChatGPT agent execution)
- [ ] JRA-1: Audit licences/electrode montage and affect targets
- [ ] JRA-2: Implement sparse EEG pipelines with reference/quality metadata
- [ ] JRA-3: Freeze held-out splits and compare baseline/transfer
- [ ] JRA-4: Reproduce with independent review and write IEEE-style paper

### Acceptance / G0–G4 publication gates
Group-safe subject/corpus transfer results, full vs sparse baseline, calibration and session/subject CI; honest limitations.

**Required evidence:** dataset rights, frozen protocol, leakage-free split, baseline, ablations, effect sizes / uncertainty, reproducible code, scientific limitations, novelty review. Planned only; do not close issue because a paper outline exists. Prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) hardware, [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) data, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) platform, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) governance as applicable. Local prospective participation <=3 staff (prefer 0–1); public existing datasets may have more participants.

## M0 · [#28](https://github.com/MatPomGit/arc-ai/issues/28)

### Paper milestone P01-M0 · Feasibility, novelty and evidence audit
**Parent issue:** [Issue 22](https://github.com/MatPomGit/arc-ai/issues/22) · **Protocol:** [study.md](study.md)
**Scope:** subject/corpus-disjoint low-channel EEG affect transfer. **Prospective local participants:** public data only, N=0.
**Priority:** P0 critical foundation.

**Objective:** Determine novel comparison of sparse-channel EEG, reference montage and cross-corpus domain shift.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Build systematic 2022–2026 evidence matrix with DOI, data splits, electrode locations and transfer method
- [ ] Check actual DEAP/DREAMER/AMIGOS access terms, label scales, references, usable signal channels
- [ ] Compare low-channel topologies against the physical Muse AF7/AF8/TP9/TP10 montage without claiming equivalence
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`results/P01-evidence.md` and `results/P01-audit.md`. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
All candidate corpora have documented rights, channel provenance and a genuine differentiation from prior low-channel transfer work; otherwise revise scope.

### Dependencies
Common prerequisites: Data licence and montage audit [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19); evaluation harness [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20).

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M1 · [#34](https://github.com/MatPomGit/arc-ai/issues/34)

### Paper milestone P01-M1 · Pre-registered experimental protocol
**Parent issue:** [Issue 22](https://github.com/MatPomGit/arc-ai/issues/22) · **Protocol:** [study.md](study.md)
**Scope:** subject/corpus-disjoint low-channel EEG affect transfer. **Prospective local participants:** public data only, N=0.
**Priority:** P0 critical foundation.

**Objective:** Freeze hypothesis and compatibility protocol for corpus, person and channel shift.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Define primary endpoint: subject-level macro-F1 or CCC, chosen according to target definition
- [ ] Specify grouped LOSO/nested validation and a held-out corpus only where targets are harmonizable
- [ ] Fix channel configurations, participant identifiers, metadata, exclusion rules, negative shuffled-label control
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`study.md` and versioned non-sensitive split specifications. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
No subject/session/window leakage; labels and montages are meaningfully comparable or scope narrowed.

### Dependencies
Previous publication gate P01-M0 (tracked in this paper's epic). Common prerequisites: Data licence and montage audit [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19); evaluation harness [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20).

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M2 · [#40](https://github.com/MatPomGit/arc-ai/issues/40)

### Paper milestone P01-M2 · Dataset, instrument and quality-assurance pipeline
**Parent issue:** [Issue 22](https://github.com/MatPomGit/arc-ai/issues/22) · **Protocol:** [study.md](study.md)
**Scope:** subject/corpus-disjoint low-channel EEG affect transfer. **Prospective local participants:** public data only, N=0.
**Priority:** P0 critical foundation.

**Objective:** Implement EEG corpus loaders and auditable preprocessing.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Add legal local data manifests and checksums; never commit raw EEG
- [ ] Implement artifact filtering, resampling and referencing with within-train normalization only
- [ ] Map actual electrode positions/references, log excluded electrodes and QC by participant/session
- [ ] Write deterministic synthetic/fixture tests including an intentionally mismatched montage
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
src/ and tests/ EEG loaders, configs/P01 preprocessing metadata. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Known corpus and sensor differences are not silently interpolated into equivalent channels.

### Dependencies
Previous publication gate P01-M1 (tracked in this paper's epic). Common prerequisites: Data licence and montage audit [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19); evaluation harness [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20).

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

### Consolidation after issue creation
- [ ] EEG corpus adapter details: preserve checksum, train-only normalization, and per-electrode montage QA; no false equivalence to Muse hardware.

Canonical M2 issue. Duplicate MatPomGit/arc-affective#34 closed; subsequent milestones refer to this issue.

## M3 · [#46](https://github.com/MatPomGit/arc-ai/issues/46)

**Publication epic:** [Issue 22](https://github.com/MatPomGit/arc-ai/issues/22). **Milestone:** P01-M3 (frozen engineering baselines). **Prerequisite:** [Issue 40](https://github.com/MatPomGit/arc-ai/issues/40) (M2) and applicable [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19)/#3 audit.

### Work units
- [ ] Train majority/regularized linear spectral baselines and compact neural model using grouped subject splits
- [ ] Compare full-channel vs realistic sparse-channel configurations without false electrode equivalence
- [ ] Log group-clustered confidence intervals, calibration, seeds, corpus/subject leakage checks
- [ ] Commit scripts, fixed splits/seeds and test logs in a reviewable PR

**Deliverables:** `results/P01-baselines.md`, `configs/` and reproducible evaluation code; keep large/personal/licensed data outside Git.

**Acceptance / gate:** Baseline tables include independent subject/corpus results, error bars and correct units. Each reported performance statistic must name its test unit, confidence interval method, and source. **No 'pass' based on an unrun training plan.**

## M4 · [#52](https://github.com/MatPomGit/arc-ai/issues/52)

**Publication epic:** [Issue 22](https://github.com/MatPomGit/arc-ai/issues/22). **Milestone:** P01-M4 (original technical contribution). **Depends on:** [Issue 46](https://github.com/MatPomGit/arc-ai/issues/46) (frozen baseline), with applicable [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)–[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) gates.

### Reviewable JRA sub-units
- [ ] Implement channel-mask and domain generalization formulation with explicit references
- [ ] Train with train-only channel selection/calibration and source-domain validation
- [ ] Benchmark inference cost against sparse/full-channel reference models
- [ ] Add deterministic unit/fault tests and implementation documentation; link PR and comparison to M3

**Deliverables:** method implementation in `src/` or `apps/`, `results/P01-method.md`, versioned configs and minimal synthetic test cases.

**Acceptance:** New method has documented algorithmic delta and comparable split/provenance. The distinct novelty claim must be backed by code and comparative engineering evidence. No paid service, no unlicensed device data, no raw volunteer recordings in Git.

## M5 · [#58](https://github.com/MatPomGit/arc-ai/issues/58)

**Publication epic:** [Issue 22](https://github.com/MatPomGit/arc-ai/issues/22). **Milestone:** P01-M5 (validation, ablations and research gates). **Depends on:** [Issue 52](https://github.com/MatPomGit/arc-ai/issues/52) (M4), data/access/ethics gates [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)/#2/#4 as applicable.

### Validation sub-units (independently verifiable JRA)
- [ ] Perform LOSO and truly held-out corpus testing only for harmonizable labels
- [ ] Ablate mask/channel-count/reference and dataset normalization; include label-shuffle controls
- [ ] Compute subject-clustered confidence intervals and identify failed transfers and confounding factors
- [ ] Document frozen protocol deviations and verify test set was not used for iterative model choices
- [ ] Publish only safe aggregated tables/figures and reproducible test commands; cite exact code SHA

**Deliverables:** `results/P01-results.md` including statistical unit, confidence intervals, uncertainty, negative controls, ablations, counterexamples and literature comparison.

**Go/no-go:** No unqualified transfer claim; submit only with measured robust gains or defensible negative study. If evidence is insufficient, explicitly mark further collection/revision or a narrower nonclinical engineering claim, not fabricated performance.

## M6 · [#64](https://github.com/MatPomGit/arc-ai/issues/64)

**Publication epic:** [Issue 22](https://github.com/MatPomGit/arc-ai/issues/22). **Milestone:** P01-M6 (submission-ready artifact, not a submission claim). **Depends on:** [Issue 58](https://github.com/MatPomGit/arc-ai/issues/58) (M5 evidence go) and unique contribution gate.

### Deliverables (JRA units)
- [ ] Complete IEEE-style IMRaD manuscript with channel/reference transfer diagrams and clear electrode geometry limitations
- [ ] Include dataset rights, held-out subject/corpus splits, baseline/ablation and subject-clustered uncertainty
- [ ] Freeze reproducibility manifest/code/figure generation, journal-fit/novelty check and submission checklist
- [ ] Freeze final main manuscript, sources/bibliography, tables/figures with axes and units, funding/data/AI-use disclosure as required
- [ ] Re-run code and tests independently from instructions; record exact version and protocol deviations
- [ ] Verify author contributions, target journal requirements and ethics/data governance; record submission DOI/ID **only if actually submitted**

**Location:** `main.tex` (or manuscript source directory), `results/P01-reproducibility.md`, `results/P01-evidence.md`.

**Acceptance:** No unsupported generalization to Muse montage or unexplained dataset shift. Close M6 only when G0–G4 evidence and journal-specific manuscript package have passed review; submission event is recorded separately if it takes place.
