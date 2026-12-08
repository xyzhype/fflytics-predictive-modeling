# FFlytics — Predictive Modeling & Forecast Evaluation

**An independently developed fantasy-football forecasting project, with a public portfolio focused on the evaluation of predictions.**

FFlytics translates statistical forecasts into weekly player rankings and lineup decision support. My work includes model development, historical validation, forecast-error analysis, and communicating uncertainty to users. The forecasting implementation remains private; selected aggregate historical results are shared below.

## What this project demonstrates

- Structuring a forecasting problem around decisions users need to make.
- Assessing point-prediction error and ranking quality as distinct objectives.
- Interpreting model bias, large misses, and evaluation-sample differences.
- Separating historical validation from prospective performance claims.
- Communicating analytical methods while protecting commercial intellectual property.

## Archived historical validation

The following aggregate results come from one archived early-season model evaluation, recorded September 22, 2026. The pooled sample contains RB, WR, and TE player-week observations across Weeks 1–5 of 2024 and 2025 and available Weeks 1–2 of 2026. The source describes training on data preceding each test season.

| Measure | Reported value |
| --- | ---: |
| Player-week observations | 3,183 |
| MAE (fantasy points) | 4.52 |
| RMSE (fantasy points) | 6.14 |
| Spearman rank correlation | 0.641 |

These are internally reported historical out-of-sample results, not current live-season accuracy or an independently certified benchmark. Repeated player-weeks are not independent players. Spearman 0.641 does not mean 64.1% accuracy. The underlying forecasts and model remain private, so this public checkout cannot independently reproduce these historical statistics. No claim of superiority to another service is made.

## Public evaluation example

[`evaluate_forecasts.py`](evaluate_forecasts.py) is a newly prepared, generic evaluation utility, independent of the FFlytics forecasting engine. It implements conventional accuracy metrics and input validation without exposing any prediction logic.

The included example contains **entirely synthetic cases and arbitrary predictions**. It is not FFlytics output, and its metrics provide no evidence of product accuracy.

```bash
python -m pip install -r requirements.txt
python evaluate_forecasts.py examples/synthetic_forecasts.csv --output results/synthetic_demo_metrics.json
```

The utility checks unique case identifiers, finite numeric values, explicit time zones, and prediction timestamps strictly preceding each event. Timestamp checks validate supplied metadata; they do not independently prove when predictions were made.

| Metric | Purpose |
| --- | --- |
| MAE | Average size of the forecast miss, in the outcome's units. |
| RMSE | Error measure that gives greater weight to large misses. |
| Bias | Average prediction minus actual; positive means overprediction. |
| Pearson correlation | Linear association between predictions and outcomes. |
| Spearman correlation | Association between predicted and observed rankings. |

A correlation is not a percentage-accuracy measure. A higher correlation does not by itself establish lower forecast error or decision value. Meaningful comparisons require matched samples, consistent scoring definitions, and comparable forecast timestamps.

## Repository contents

- `evaluate_forecasts.py`: generic metric calculations and input validation.
- `examples/synthetic_forecasts.csv`: clearly labeled synthetic data.
- `results/synthetic_demo_metrics.json`: reproducible example output, not product performance.
- `VALIDATION_NOTES.md`: evaluation design principles and scope.
- `historical_validation_summary.csv`: the approved aggregate historical snapshot, distinct from the synthetic demonstration.

This public repository contains no FFlytics prediction formulas, feature definitions, learned coefficients, model artifacts, proprietary ranking logic, data pipelines, production code, real forecast rows. Evaluation-metric formulas in the example are standard statistical definitions, not FFlytics prediction formulas.
