# Evaluation scope

The public code and example data were prepared for this portfolio. They illustrate conventional forecast assessment and input checks; they are not an export of the FFlytics production or historical audit pipelines.

## Demonstration

- Every example case and prediction is synthetic.
- The example is not an accuracy benchmark for FFlytics.
- Error is defined as prediction minus actual.
- Undefined correlations from constant vectors are returned as null.
- Missing/non-finite scores, duplicate case identifiers, unzoned timestamps, and predictions timestamped at or after the event are rejected.
- Metadata checks alone do not establish genuine prospective issuance.

## Principles for real evaluation

Use clearly defined eligible samples and consistent scoring. Preserve prediction timestamps before outcomes are known, report forecast coverage, and distinguish historical validation from live testing. Repeated observations from the same players or weeks can limit statistical independence. Compare competing systems only on matched observations and comparable information cutoffs. This repository makes no competitor-performance claim.

No real forecast pairs are included. Only the approved aggregate historical snapshot is public.

## Archived historical snapshot

Recorded in an internal validation output dated September 22, 2026: 3,183 RB/WR/TE player-week observations; MAE 4.52 fantasy points; RMSE 6.14; Spearman 0.641. The pooled early-season evaluation spans 2024 and 2025 Weeks 1–5 and available 2026 Weeks 1–2, using training data preceding each test season as described by the source. Values are rounded as printed. The private model and prediction pairs are excluded, so the historical statistics are documented rather than independently reproducible here.
