# Prospective study plan: MSC-AGN-P02

scientific_owner: Mateusz Pomianek (MatPomGit)

Status: IDEA_HOLD; no frozen protocol or results.

## Research question

Can a selective identity assistant reduce false identifications while preserving usable correct-identification coverage?

## Proposed hypothesis H1

Allowing abstention and user confirmation reduces erroneous identity suggestions relative to forced identification at an explicitly reported coverage.

## Design and population

Offline benchmark using synthetic or properly licensed, consented face sets and opt-in known-person galleries; include unknown identities and changes in illumination or viewpoint. No covert identification.

Eligible opt-in image data or synthetic identities; no patient recruitment at this stage

Unit of analysis: Independent identity; images nested within identity. Sample size is not yet determined.

## Primary outcome

False accepted identity suggestions per eligible encounter (proportion). Wrong named suggestions divided by all prespecified eligible encounters at matched coverage; distinguish known and unknown identities.

## Secondary outcomes

Correct coverage, abstention rate and calibration.

## Analysis and limitations

Identity-disjoint train/calibration/test sets; compare fixed thresholds and forced identification, quantify uncertainty by identity clustering.

Identity assistance is opt-in and limited to consenting known persons. Clinical usefulness is not inferred from benchmark performance. Distinct from object recognition assistance in MSC-AGN-P01.

Protocol and ethics: Unverified; no recruitment or data collection is authorized by this plan. Machine-readable plan: [study.yaml](study.yaml).

## Dedicated sensitivity analysis (E1.19)

The E1.18 GLMM results do not calibrate this identity-cluster benchmark. Generate paired scores for known and unknown identities, with variable gallery size, encounter counts, within-identity dependence and illumination shift. Freeze the selective threshold on separate calibration identities. Evaluate the paired identity bootstrap at common coverage, preserving known/unknown strata; report unconditional error and coverage jointly. Determine the number of independent identities rather than the number of images.
