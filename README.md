# Business Days Calculator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Count working days between two dates and find the date N business days after a given date — skipping weekends and optional holidays.

## Features
- Count business days between two dates (inclusive)
- Add N business days to a date
- Skip custom holidays with `--holidays`
- Accepts `YYYY-MM-DD` or the word `today`

## How to Run
```bash
python3 business_days_calculator.py count 2026-12-01 2026-12-31
python3 business_days_calculator.py add 2026-12-07 10
python3 business_days_calculator.py count 2026-12-01 2026-12-31 --holidays 2026-12-25
```

## Example output
```
2026-12-01 to 2026-12-31
Calendar days: 31
Business days: 23
Weekend/holiday days: 8

10 business day(s) after 2026-12-07 (Monday)
= 2026-12-21 (Monday)
```

## Author
Shabd Vyas
