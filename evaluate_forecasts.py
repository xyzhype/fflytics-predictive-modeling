"""Generic forecast evaluation; no FFlytics forecasting logic is included."""
import argparse
import csv
from datetime import datetime
import json
from pathlib import Path
import numpy as np
from scipy.stats import pearsonr, spearmanr

REQUIRED = {'case_id', 'prediction_time', 'event_time', 'prediction', 'actual'}

def timestamp(value):
    dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if dt.tzinfo is None or dt.utcoffset() is None:
        raise ValueError('Timestamps must include an explicit UTC offset.')
    return dt

def evaluate(path):
    with Path(path).open(newline='', encoding='utf-8') as handle:
        reader = csv.DictReader(handle)
        if not REQUIRED.issubset(reader.fieldnames or []):
            raise ValueError('Required columns: ' + ', '.join(sorted(REQUIRED)))
        rows = list(reader)
    if len(rows) < 2:
        raise ValueError('At least two scored cases are required.')
    identifiers = [r['case_id'].strip() for r in rows]
    if not all(identifiers) or len(set(identifiers)) != len(identifiers):
        raise ValueError('case_id must be nonempty and unique.')
    for row in rows:
        if timestamp(row['prediction_time']) >= timestamp(row['event_time']):
            raise ValueError('Every prediction must precede its event.')
    pred = np.array([float(r['prediction']) for r in rows])
    actual = np.array([float(r['actual']) for r in rows])
    if not (np.isfinite(pred).all() and np.isfinite(actual).all()):
        raise ValueError('Predictions and actuals must all be finite.')
    error = pred - actual
    nonconstant = np.ptp(pred) > 0 and np.ptp(actual) > 0
    return {
        'n': len(rows),
        'mae': float(np.mean(np.abs(error))),
        'rmse': float(np.sqrt(np.mean(error ** 2))),
        'bias_prediction_minus_actual': float(np.mean(error)),
        'pearson': float(pearsonr(pred, actual).statistic) if nonconstant else None,
        'spearman': float(spearmanr(pred, actual).statistic) if nonconstant else None,
    }

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input_csv', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    metrics = evaluate(args.input_csv)
    text = json.dumps(metrics, indent=2, allow_nan=False) + '\n'
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding='utf-8')
    print(text, end='')
