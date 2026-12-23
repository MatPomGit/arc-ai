# ROADMAP — MSC-AFFECT-P01

Plan kanoniczny, 2026-12-01. [Protokół](study.md), [manuskrypt](main.tex). Niniejsza roadmapa jest jedynym rejestrem kolejności, statusów i dowodów M0–M6. Issues służą wyłącznie konkretnym usterkom, blokadom lub wspólnym zależnościom. Status początkowy: NOT_VERIFIED (brak potwierdzenia pełnego odbioru, nie cofa wcześniejszego postępu). Przed pracą sprawdzić aktualne dowody i wymagane zgody. Nowe raporty w results/, kod analityczny w analysis/, oprogramowanie współdzielone u właściciela. Wymagania naukowe pozostają bez zmian. Następne zadanie: pierwszy niezweryfikowany dopuszczalny etap M0–M6; aktualizować checklistę, status i odnośnik do dowodu na exact SHA w tym samym PR.

## Zakres i bramki

**Publication track P01.** [Full proposal](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/papers/P01-low-channel-transfer.md). [Methods](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/docs/methodology.md).

### Scope & dataset/instrumentation gate
Verify actual access and rights for DEAP, DREAMER and AMIGOS; evaluate grouped LOSO, channel sparseness and corpus shift; never imply Muse-equivalent electrode positions.

### Implementation steps (each checkbox = 1 JRA; one ChatGPT agent execution)
- [ ] JRA-1: Audit licences/electrode montage and affect targets
- [ ] JRA-2: Implement sparse EEG pipelines with reference/quality metadata
- [ ] JRA-3: Freeze held-out splits and compare baseline/transfer
- [ ] JRA-4: Reproduce with independent review and write IEEE-style paper

### Acceptance / G0–G4 publication gates
Group-safe within-corpus full vs sparse baseline, calibration and participant-level CI; cross-corpus transfer only if a second corpus qualifies; honest limitations.

**Required evidence:** dataset rights, frozen protocol, leakage-free split, baseline, ablations, effect sizes / uncertainty, reproducible code, scientific limitations, novelty review. Planned only; do not mark a stage complete because a paper outline exists. Prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) hardware, [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) data, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) platform, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) governance as applicable. Local prospective participation <=3 staff (prefer 0–1); public existing datasets may have more participants.

## M0

Status: NOT_VERIFIED (częściowe dowody M0, 2026-12-14). [Macierz literatury](results/P01-evidence.md), [audyt danych i montażu](results/P01-audit.md), commit dowodowy `75e3d3f0a95c4b6b68f7e41a71c1d86cf866d38f`. Przegląd ukierunkowany, nie systematyczny; FACED warunkowy, brak kwalifikacji danych i referencji. Checklisty pozostają otwarte. Weryfikacja czterech najbliższych pełnych tekstów, licencji, semantyki walencji i referencji akwizycji FACED oraz warunku wspólnej referencji: commit dowodowy `eb4800c85f35f664d804f1b2c9bce7045153ca33`. Nadal brak S2/S3, operatora po konwersji i potwierdzenia dostępu do danych. Dalsza ekstrakcja 5 pozycji i decyzja o jednym warunkowym korpusie FACED, odroczenie cross-corpus, wyłączenie GAMEEMO v3: commit dowodowy `935f47e0cf160ab2f6bf2067ca312f49d99da375`. Pozostałe trzy pełne teksty oraz autorytatywna mapa/referencja i kwalifikacja dostępu FACED wymagają nowych dowodów. Nie powtarzać odczytów bez nowego wejścia. M1 i badania empiryczne odroczone; rozliczyć wykonany zakres PR niezależnie od odbioru M0. Ujednolicenie pytania w manuskrypcie: `8da0f0de2af0848712b40c063fe483b0c12a1997`.

### Paper milestone P01-M0 · Feasibility, novelty and evidence audit
**Parent issue:** niniejsza roadmapa · **Protocol:** [study.md](study.md)
**Scope:** participant-disjoint within-corpus low-channel EEG comparison; cross-corpus transfer only with a second qualified corpus. **Prospective local participants:** public data only, N=0.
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
The primary corpus has documented rights and channel provenance, and the comparison has documented scientific value; any additional corpus must independently qualify before cross-corpus inference.

### Dependencies
Common prerequisites: Data licence and montage audit [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19); evaluation harness [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20).

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M1

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

### Paper milestone P01-M1 · Pre-registered experimental protocol
**Parent issue:** niniejsza roadmapa · **Protocol:** [study.md](study.md)
**Scope:** participant-disjoint within-corpus low-channel EEG comparison; cross-corpus transfer only with a second qualified corpus. **Prospective local participants:** public data only, N=0.
**Priority:** P0 critical foundation.

**Objective:** Freeze hypothesis and compatibility protocol for corpus, person and channel shift.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Define primary endpoint: participant-level CCC for continuous valence; MSE secondary; classification metrics only for a separately justified alternative target
- [ ] Specify participant-disjoint lockbox and grouped inner validation; LOSO descriptive; optional held-out corpus only where targets are harmonizable
- [ ] Fix channel configurations, participant identifiers, metadata, exclusion rules, negative shuffled-label control
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`study.md` and versioned non-sensitive split specifications. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
No subject/session/window leakage; labels and montages are meaningfully comparable or scope narrowed.

### Dependencies
Previous publication gate P01-M0 (tracked in this roadmap). Common prerequisites: Data licence and montage audit [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19); evaluation harness [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20).

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M2

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

### Paper milestone P01-M2 · Dataset, instrument and quality-assurance pipeline
**Parent issue:** niniejsza roadmapa · **Protocol:** [study.md](study.md)
**Scope:** participant-disjoint within-corpus low-channel EEG comparison; cross-corpus transfer only with a second qualified corpus. **Prospective local participants:** public data only, N=0.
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
Previous publication gate P01-M1 (tracked in this roadmap). Common prerequisites: Data licence and montage audit [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19); evaluation harness [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20).

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

### Consolidation after issue creation
- [ ] EEG corpus adapter details: preserve checksum, train-only normalization, and per-electrode montage QA; no false equivalence to Muse hardware.

Canonical M2 stage; subsequent milestones refer to M2.

## M3

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P01-M3 (frozen engineering baselines). **Prerequisite:** M2 (M2) and applicable [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19)/[Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) audit.

### Work units
- [ ] Train majority/regularized linear spectral baselines and compact neural model using grouped subject splits
- [ ] Compare full-channel vs realistic sparse-channel configurations without false electrode equivalence
- [ ] Log group-clustered confidence intervals, calibration, seeds, corpus/subject leakage checks
- [ ] Commit scripts, fixed splits/seeds and test logs in a reviewable PR

**Deliverables:** `results/P01-baselines.md`, `configs/` and reproducible evaluation code; keep large/personal/licensed data outside Git.

**Acceptance / gate:** Baseline tables include held-out participant results, error bars and correct units; include held-out corpus results only if the optional second corpus qualifies. Each reported performance statistic must name its test unit, confidence interval method, and source. **No 'pass' based on an unrun training plan.**

## M4

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P01-M4 (original technical contribution). **Depends on:** M3 (frozen baseline), with applicable [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)–[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) gates.

### Reviewable JRA sub-units
- [ ] Implement channel-mask and domain generalization formulation with explicit references
- [ ] Train with train-only channel selection/calibration and source-domain validation
- [ ] Benchmark inference cost against sparse/full-channel reference models
- [ ] Add deterministic unit/fault tests and implementation documentation; link PR and comparison to M3

**Deliverables:** method implementation in `src/` or `apps/`, `results/P01-method.md`, versioned configs and minimal synthetic test cases.

**Acceptance:** New method has documented algorithmic delta and comparable split/provenance. The distinct novelty claim must be backed by code and comparative engineering evidence. No paid service, no unlicensed device data, no raw volunteer recordings in Git.

## M5

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P01-M5 (validation, ablations and research gates). **Depends on:** M4 (M4), data/access/ethics gates [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)/[Issue 19](https://github.com/MatPomGit/arc-ai/issues/19)/[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) as applicable.

### Validation sub-units (independently verifiable JRA)
- [ ] Perform descriptive LOSO sensitivity analysis; optional truly held-out corpus testing only for qualified harmonizable labels
- [ ] Ablate mask/channel-count/reference and dataset normalization; include label-shuffle controls
- [ ] Compute subject-clustered confidence intervals and identify failed transfers and confounding factors
- [ ] Document frozen protocol deviations and verify test set was not used for iterative model choices
- [ ] Publish only safe aggregated tables/figures and reproducible test commands; cite exact code SHA

**Deliverables:** `results/P01-results.md` including statistical unit, confidence intervals, uncertainty, negative controls, ablations, counterexamples and literature comparison.

**Go/no-go:** No unqualified transfer claim; submit only with measured robust gains or defensible negative study. If evidence is insufficient, explicitly mark further collection/revision or a narrower nonclinical engineering claim, not fabricated performance.

## M6

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P01-M6 (submission-ready artifact, not a submission claim). **Depends on:** M5 (M5 evidence go) and unique contribution gate.

### Deliverables (JRA units)
- [ ] Complete IEEE-style IMRaD manuscript with channel/reference transfer diagrams and clear electrode geometry limitations
- [ ] Include dataset rights, held-out participant splits (corpus splits if qualified), baseline/ablation and subject-clustered uncertainty
- [ ] Freeze reproducibility manifest/code/figure generation, journal-fit/novelty check and submission checklist
- [ ] Freeze final main manuscript, sources/bibliography, tables/figures with axes and units, funding/data/AI-use disclosure as required
- [ ] Re-run code and tests independently from instructions; record exact version and protocol deviations
- [ ] Verify author contributions, target journal requirements and ethics/data governance; record submission DOI/ID **only if actually submitted**

**Location:** `main.tex` (or manuscript source directory), `results/P01-reproducibility.md`, `results/P01-evidence.md`.

**Acceptance:** No unsupported generalization to Muse montage or unexplained dataset shift. Close M6 only when G0–G4 evidence and journal-specific manuscript package have passed review; submission event is recorded separately if it takes place.

## Audyt metodologiczny M0/M1 (2026-12-13, PARTIAL)

Baza 6aab329637b434071901177c39d11097e32f0da6. Zachowano dotychczasowe CCC, ridge, rozłączne osoby i warunkową zgodność montażu. Wybrano niezależny podział grupowy: development z wewnętrzną walidacją grupową i jednokrotny lockbox uczestników dla wnioskowania warunkowego względem zamrożonego modelu. LOSO pozostaje opisową analizą wrażliwości, nie niezależnymi replikami treningu. Pierwszy cel: FACED (tylko po kwalifikacji), cztery udokumentowane elektrody wybrane bez wyników testowych; jeśli cztery nie są kompatybilne, nie wybierać zamiennika na podstawie skuteczności. CCC undefined dla stałego celu pozostaje bez zmian. Brak kwalifikacji danych oznacza NOT_ESTIMABLE. Nie zmieniono istniejących dowodów, statusów etapów, historycznych źródeł ani zamrożenia. Następne: M0, kwalifikacja danych/sprzętu i odbiór decyzji; M1 po spełnieniu zależności.


## Ścieżka publikacyjna do zgłoszenia

M6 obejmuje wybór czasopisma i odbiór kompletnego pakietu po G0–G4; nie powtarzać tych prac.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Autor zatwierdza dokładną wersję i dokonuje faktycznego zgłoszenia; zapisać potwierdzenie redakcji, datę, ID, czasopismo i wersję. | M6 i G0–G4, BLOCKED |
