# Data Processing Notes

## Source
inputs/practice-data.csv

## Output
outputs/validated-practice-data.csv

## Processing
The supplied CSV is validated against the documented project rules.
A separate working copy is generated only after successful validation.

## Decisions
- All 24 supplied records are preserved.
- Original field names and values are retained.
- No missing values are imputed.
- No currency is inferred for unit_cost.
- The original input is never overwritten.

## Result
The working dataset is a validated copy of the supplied synthetic
practice data. No value transformations were necessary.