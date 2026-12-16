# Prospective study plan: MSC-APH-P01

scientific_owner: Mateusz Pomianek (MatPomGit)

Status: IDEA_HOLD; no frozen protocol or results.

## Research question

Does uncertainty-aware multimodal language assistance preserve intended meaning more reliably than text-only suggestions?

## Proposed hypothesis H1

At comparable suggestion coverage, multimodal assistance with explicit confirmation reduces intent-mismatch errors relative to a text-only baseline.

## Design and population

Offline benchmark with matched communication scenarios, ambiguous inputs and an explicit clarification option; compare text-only and multimodal suggestions with the same available task information. Start with synthetic scenarios; qualify licensed data and human ratings separately.

Synthetic communication scenarios; later eligible, consented aphasia data if approved

Unit of analysis: Independent communication scenario; variants nested within scenario. Sample size is not yet determined.

## Primary outcome

Incorrect interpretation per eligible scenario at matched suggestion coverage (proportion). Number of accepted suggestions inconsistent with a prespecified intent reference divided by eligible scenarios; report coverage and abstention separately.

## Secondary outcomes

Clarification rate, latency and semantic adequacy.

## Analysis and limitations

Paired scenario-level error differences and uncertainty intervals; report coverage-error curves with thresholds fixed on development cases. Independent clinical and linguistic review of the reference rubric.

The method addresses assistive intent preservation, not diagnosis or treatment. The user must confirm the intended message; no autonomous sending or reinterpretation of consent. Distinct from MSC-APH-P02, which concerns naming practice.

Protocol and ethics: Unverified; no recruitment or data collection is authorized by this plan. Machine-readable plan: [study.yaml](study.yaml).
