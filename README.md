# My-Reef

Small, dependency-free tools for summarizing reef aquarium water logs.

| Item | Details |
| --- | --- |
| Developer | Farhan Anggraini — Pontianak |
| Runtime | Python 3.10+; standard library only |
| Module | `my_reef/core.py` |
| Input | UTF-8 CSV with `parameter,value` columns |
| Output | Count, mean, minimum, maximum, outside-range count |
| Tests | `TZ=UTC python -m unittest -v` |

## CSV format

```csv
parameter,value
temperature_c,25.5
salinity_ppt,35
ph,8.2
```

## Usage

Run from the repository root; `my_reef` is a namespace package, so no installation is needed.

```python
from my_reef.core import load_csv, summarize

report = summarize(load_csv("water.csv"))
print(report)
```

Unknown parameters, non-finite numbers, missing values, and missing required columns raise `ValueError`. Invalid data rows include their CSV line number. Empty input produces an empty report.

Reference ranges are inclusive: temperature 24–27 °C, salinity 34–36 ppt, and pH 8.0–8.4. These are general guides, not species-specific care advice. Summaries combine all rows per parameter; they do not track dates or trends.
