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

No real forecast pairs or internal product performance statistics are included.
