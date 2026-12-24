# Can a correct answer cite the wrong year?

An analyst asks for the **FY2024 operating margin**. A model answers **12.50%** and cites the 2023 figures. A grader that checks only the number accepts the answer.

| Synthetic filing | FY2023 | FY2024 |
| --- | ---: | ---: |
| Revenue (million KRW) | 800 | 1,200 |
| Operating profit (million KRW) | 100 | 150 |
| Operating margin | 12.50% | 12.50% |

Both years give the same ratio. For FY2024, the calculation is `150 / 1,200 × 100 = 12.50%`. The year matters even when the arithmetic works out.

## Run locally

Use Python 3.10 or later. The checker uses the standard library and runs offline.

```sh
git clone https://github.com/Ammuujin/Ammuujin.git
cd Ammuujin/examples/filing-check
python3 check.py
python3 -m unittest -v
```

The four [sample answers](answers.json) isolate the three checks. Each row below is a hand-written example.

```text
FY2024 operating margin: 12.50%
Case         Value  Unit  Evidence  Overall
correct      PASS   PASS  PASS      PASS
wrong year   PASS   PASS  FAIL      FAIL
wrong unit   PASS   FAIL  PASS      FAIL
wrong value  FAIL   PASS  PASS      FAIL
Value only: 3/4
All checks: 1/4
```

## Try a different answer

Save this as `trial.json`, then run `python3 check.py trial.json`.

```json
{
  "mixed years": {
    "value": "12.50",
    "unit": "%",
    "cells": ["2024.operating_profit", "2023.revenue"]
  }
}
```

The evidence check fails. Change `2023.revenue` to `2024.revenue` and run it again. All three checks should now pass.

## What the checker measures

[The scorer](check.py) computes the target from the requested year independently of the answer. It compares the reported value with the reference rounded to two decimal places, requires the unit `%`, and checks that the answer cites exactly the two required cells in either order. [The tests](test_check.py) cover missing and duplicate citations, malformed values, rounding, losses, and zero revenue.

This example checks structured answers to one question. A correct citation alone cannot establish how a model reached its answer. The fixtures are synthetic and illustrate the scoring rule. The [separate DART pilot](https://amuujin-portfolio.web.app/projects/dart-financial-statements) shows model responses alongside real Korean filings.
