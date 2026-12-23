# ROADMAP — MSC-AFFECT-P04

Plan kanoniczny, 2026-12-01. [Protokół](study.md), [manuskrypt](main.tex). Niniejsza roadmapa jest jedynym rejestrem kolejności, statusów i dowodów M0–M6. Issues służą wyłącznie konkretnym usterkom, blokadom lub wspólnym zależnościom. Status początkowy: NOT_VERIFIED (brak potwierdzenia pełnego odbioru, nie cofa wcześniejszego postępu). Przed pracą sprawdzić aktualne dowody i wymagane zgody. Nowe raporty w results/, kod analityczny w analysis/, oprogramowanie współdzielone u właściciela. Wymagania naukowe pozostają bez zmian. Następne zadanie: pierwszy niezweryfikowany dopuszczalny etap M0–M6; aktualizować checklistę, status i odnośnik do dowodu na exact SHA w tym samym PR.

## Zakres i bramki

**Publication track P04.** [Full proposal](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/papers/P04-private-vision.md). [Methods](https://github.com/MatPomGit/arc-affective/blob/feat/research-portfolio-foundation-20261029/docs/methodology.md).

### Scope & dataset/instrumentation gate
Conditional Aff-Wild2 or qualified DISFA laboratory fallback for reference AU labels; AFEW-VA excluded for the primary endpoint. No eligible corpus yet. Local labelled test only; webcam timing separately authorised; no persisted facial video in the inference path.

### Implementation steps (each checkbox = 1 JRA; one ChatGPT agent execution)
- [ ] JRA-1: Audit video datasets and privacy requirements
- [ ] JRA-2: Build landmarks-only local pipeline without frame storage
- [ ] JRA-3: Compare full-frame vs landmarks under restrictions
- [ ] JRA-4: Audit retention and report performance with CIs

### Acceptance / G0–G4 publication gates
Accuracy/latency/retention trade-off and technical privacy tests, realistic light and occlusion; no mind-reading claims.

**Required evidence:** dataset rights, frozen protocol, leakage-free split, baseline, ablations, effect sizes / uncertainty, reproducible code, scientific limitations, novelty review. Planned only; do not mark a stage complete because a paper outline exists. Prerequisites: [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18) hardware, [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) data, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) platform, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) governance as applicable. Local prospective participation <=3 staff (prefer 0–1); public existing datasets may have more participants.

## M0

Status: PARTIAL. Dowód częściowy: [P04-evidence.md](results/P04-evidence.md), [commit](https://github.com/MatPomGit/arc-ai/commit/da6c8021904182795ec8e4b7f8b6e677d276d62f), 2026-12-14. Przegląd celowany wskazuje wkład porównawczy, Aff-Wild2 warunkowo, DISFA rezerwowo; AFEW-VA nie dostarcza referencyjnych AU. Model zagrożeń opracowany, testy niewykonane. E3: [dowód](https://github.com/MatPomGit/arc-ai/commit/b01fb989fe490948314ff59a74dfd40a254909d6): warunki dostępu potwierdzone, treść EULA UNAVAILABLE, oficjalny test wymaga egress; FaceMesh V2 Apache 2.0, proponowany MobileNetV3-Small bez wag zewnętrznych. Benchmark odroczony; brak praw, splitu i pełnej kwalifikacji pakietu. E4: ujednolicono manuskrypt, study.md, study.yaml i bibliografię z dowodem M0; bez zmiany estymandu. Następne: walidacja techniczna i CI dokładnego HEAD; M1 dopiero po odbiorze M0. Bez GO i pomiarów.

### Paper milestone P04-M0 · Feasibility, novelty and evidence audit
**Parent issue:** niniejsza roadmapa · **Protocol:** [study.md](study.md)
**Scope:** privacy-preserving facial behavior inference with no image retention. **Prospective local participants:** public video for utility + optional N=1 on-device performance.
**Priority:** P0 critical foundation.

**Objective:** Determine uniqueness of ephemeral video/landmark affect inference.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Review recent affect-in-the-wild and privacy-preserving computer vision baselines
- [ ] Audit Aff-Wild2, AFEW-VA and alternatives for video/landmark/label permissions
- [x] Build threat model including re-identification from landmarks and leaked embeddings
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`results/P04-evidence.md` plus threat model. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
No assumption that landmarks are anonymous or that facial movement proves emotion.

### Dependencies
Common prerequisites: [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) lawful face video access, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) privacy threat model, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) measurement.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M1

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

### Paper milestone P04-M1 · Pre-registered experimental protocol
**Parent issue:** niniejsza roadmapa · **Protocol:** [study.md](study.md)
**Scope:** privacy-preserving facial behavior inference with no image retention. **Prospective local participants:** public video for utility + optional N=1 on-device performance.
**Priority:** P0 critical foundation.

**Objective:** Freeze utility/retention/latency endpoints and data protocol.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Choose affect CCC where annotations allow, AU F1 and p95/99 device latency
- [ ] Define participant-disjoint official or auditable splits and illumination/occlusion bins
- [ ] Specify memory/video logging prohibition and explicit allowed derived features
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
`study.md` and privacy retention checklist. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Permissions and test partitions approved before model tuning.

### Dependencies
Previous publication gate P04-M0 (tracked in this roadmap). Common prerequisites: [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) lawful face video access, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) privacy threat model, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) measurement.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

## M2

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

### Paper milestone P04-M2 · Dataset, instrument and quality-assurance pipeline
**Parent issue:** niniejsza roadmapa · **Protocol:** [study.md](study.md)
**Scope:** privacy-preserving facial behavior inference with no image retention. **Prospective local participants:** public video for utility + optional N=1 on-device performance.
**Priority:** P0 critical foundation.

**Objective:** Implement frame-ephemeral RGB inference.

### Concrete tasks (each checkbox is an independent JRA work unit)
- [ ] Build local camera input, time-stamped landmark extraction and video-free transient buffers
- [ ] Disable persistent face frame logs, debug snapshots, CI output and cloud transfer
- [ ] Add automated mocks verifying no image bytes written to disk
- [ ] Commit reproducible implementation, documentation and tests by PR; link its exact commit and available evidence

### Deliverable
src/ webcam prototype and privacy tests. Restricted data/recordings stay offline and excluded from Git.

### Go/no-go acceptance criteria
Privacy tests pass; live input works locally without storing face pixels.

### Dependencies
Previous publication gate P04-M1 (tracked in this roadmap). Common prerequisites: [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19) lawful face video access, [Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) privacy threat model, [Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) measurement.

### Evidence required to close
Check-list completed, reviewable files and tests, frozen measurement definitions, limitations and documented G0–G4 gate status. **Do not close on plan-only work.** Zero paid services. All prospective trials require applicable ethics/privacy approval.

### Consolidation after issue creation
- [ ] Visual inference details: transient frame buffers only, retention failure injection and audit of all debug/snapshot paths.

Canonical M2 stage; subsequent milestones refer to M2.

## M3

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P04-M3 (frozen engineering baselines). **Prerequisite:** M2 (M2) and applicable [Issue 19](https://github.com/MatPomGit/arc-ai/issues/19)/[Issue 20](https://github.com/MatPomGit/arc-ai/issues/20) audit.

### Work units
- [ ] Train appropriately licensed public-data frame/landmark models on legal person-disjoint splits
- [ ] Contrast landmark-only, simple temporal and compact frame-based inference under matched resources
- [ ] Report CCC/AU F1 as applicable, occlusion groups, p95 latency and privacy limitations
- [ ] Commit scripts, fixed splits/seeds and test logs in a reviewable PR

**Deliverables:** `results/P04-baselines.md`, `configs/` and reproducible evaluation code; keep large/personal/licensed data outside Git.

**Acceptance / gate:** Demonstrate measured privacy-utility baseline under consistent dataset splits. Each reported performance statistic must name its test unit, confidence interval method, and source. **No 'pass' based on an unrun training plan.**

## M4

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P04-M4 (original technical contribution). **Depends on:** M3 (frozen baseline), with applicable [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)–[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) gates.

### Reviewable JRA sub-units
- [ ] Implement transient temporal landmark aggregation and confidence masking
- [ ] Add explicit TTL and no-persistence to derived feature buffers/logging
- [ ] Compare throughput/memory with compact frame model under identical test conditions
- [ ] Add deterministic unit/fault tests and implementation documentation; link PR and comparison to M3

**Deliverables:** method implementation in `src/` or `apps/`, `results/P04-method.md`, versioned configs and minimal synthetic test cases.

**Acceptance:** Auditable no-raw-frame policy and accurate accounting of residual identifying risk. The distinct novelty claim must be backed by code and comparative engineering evidence. No paid service, no unlicensed device data, no raw volunteer recordings in Git.

## M5

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P04-M5 (validation, ablations and research gates). **Depends on:** M4 (M4), data/access/ethics gates [Issue 18](https://github.com/MatPomGit/arc-ai/issues/18)/[Issue 19](https://github.com/MatPomGit/arc-ai/issues/19)/[Issue 21](https://github.com/MatPomGit/arc-ai/issues/21) as applicable.

### Validation sub-units (independently verifiable JRA)
- [ ] Test low light, partial face occlusion, sensor dropout, frame jitter and dataset identity shift
- [ ] Ablate landmarks vs pixel model and feature retention, quantify on-device RAM/p95 latency
- [ ] Pen-test accidental frame/log persistence and document non-anonymity of embeddings/landmarks
- [ ] Document frozen protocol deviations and verify test set was not used for iterative model choices
- [ ] Publish only safe aggregated tables/figures and reproducible test commands; cite exact code SHA

**Deliverables:** `results/P04-results.md` including statistical unit, confidence intervals, uncertainty, negative controls, ablations, counterexamples and literature comparison.

**Go/no-go:** No raw frame retention on intended local path; performance effects measured with participant-disjoint CIs. If evidence is insufficient, explicitly mark further collection/revision or a narrower nonclinical engineering claim, not fabricated performance.

## M6

Status: NOT_VERIFIED. Dowód odbioru: do ustalenia na podstawie rzeczywistych artefaktów.

**Publication epic:** niniejsza roadmapa. **Milestone:** P04-M6 (submission-ready artifact, not a submission claim). **Depends on:** M5 (M5 evidence go) and unique contribution gate.

### Deliverables (JRA units)
- [ ] Describe architecture and tested threat/retention model without claiming formal anonymity
- [ ] Show participant-disjoint accuracy, low-light/occlusion robustness, RAM and p95 latency
- [ ] Publish permitted code/aggregates; verify face-video/embedding license and IEEE references
- [ ] Freeze final main manuscript, sources/bibliography, tables/figures with axes and units, funding/data/AI-use disclosure as required
- [ ] Re-run code and tests independently from instructions; record exact version and protocol deviations
- [ ] Verify author contributions, target journal requirements and ethics/data governance; record submission DOI/ID **only if actually submitted**

**Location:** `main.tex` (or manuscript source directory), `results/P04-reproducibility.md`, `results/P04-evidence.md`.

**Acceptance:** Explicitly state residual privacy risk of landmarks/embeddings. Close M6 only when G0–G4 evidence and journal-specific manuscript package have passed review; submission event is recorded separately if it takes place.

## Audyt metodologiczny M0/M1 (2026-12-13, PARTIAL)

Baza: 7bf885bed1d119144d2267c223d0ecb37ba0890b. Wybrano obserwowalne jednostki działania twarzy (AU), nie emocje. Główna miara: różnica macro-F1 dla z góry wskazanych AU, przy identycznej retencji i rozłącznych tożsamościach. Landmarki + regresja logistyczna wobec kompaktowego modelu obrazu. Audyt braku utrwalania pikseli nie oznacza anonimizacji. Wdrożono spójne rozstrzygnięcie w study.md, study.yaml i main.tex. Nie potwierdzono kompletności literatury, danych, licencji, mocy ani wykonania benchmarku. Następne: M0, kwalifikacja źródeł i odbiór decyzji; M1 po spełnieniu zależności. Nie zmieniono statusów etapów.


## Ścieżka publikacyjna do zgłoszenia

M6 obejmuje wybór czasopisma i odbiór kompletnego pakietu po G0–G4; nie powtarzać tych prac.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Autor zatwierdza dokładną wersję i dokonuje faktycznego zgłoszenia; zapisać potwierdzenie redakcji, datę, ID, czasopismo i wersję. | M6 i G0–G4, BLOCKED |
