
# Week 9 - Data Quality and Leakage

## Dataset

Synthetic enterprise service tickets created for learning purposes.
No real government, employee, or customer information is included.

## Data Quality Results

- Original records: 10
- Exact duplicate records removed: 1
- Invalid records rejected: 4
- Valid records retained: 5

## Cleaning Assumptions

- Department names are standardized to uppercase.
- Valid departments are IT, HR, and TRAINING.
- Resolution hours must be finite, numeric, and nonnegative.
- Missing or invalid values are rejected rather than invented.
- Conflicting duplicate ticket identifiers are rejected.
- The original dataset is preserved for reproducibility.

## Data Leakage Risks

- Do not use actual resolution times as input when predicting them.
- Do not use future ticket information for historical predictions.
- Prevent overlapping records across training and evaluation datasets.
- Fit learned preprocessing transformations using training data only.
- Keep sealed evaluation questions and answers out of training,
  development, model prompts, and CI.

## Limitations

- The dataset is synthetic and intentionally small.
- Removing incomplete records could introduce selection bias.
- Rejected records are displayed in the terminal.
- Results do not represent actual enterprise performance.

## Engineering Outcome

A reproducible data cleaning workflow that profiles, standardizes,
validates, and exports structured data.
