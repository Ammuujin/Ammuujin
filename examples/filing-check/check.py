"""Score answers to one operating-margin question against a synthetic filing."""

import argparse
import json
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

# Both years have the same margin. A number-only check cannot tell them apart.
FILING = {
    "2023": {"revenue": 800, "operating_profit": 100},
    "2024": {"revenue": 1200, "operating_profit": 150},
}
YEAR = "2024"
EXAMPLES = Path(__file__).with_name("answers.json")


@dataclass(frozen=True)
class Score:
    value: bool
    unit: bool
    evidence: bool

    @property
    def passed(self) -> bool:
        return self.value and self.unit and self.evidence


def operating_margin(revenue: int, operating_profit: int) -> Decimal:
    """Return the margin in percent, rounded to two decimal places."""
    if revenue == 0:
        raise ValueError("Operating margin is undefined for zero revenue")
    return (Decimal(operating_profit) * 100 / revenue).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )


def score(answer: dict, year: str = YEAR) -> Score:
    """Check a prediction without trusting its choice of source cells."""
    expected = operating_margin(**FILING[year])
    required = {f"{year}.revenue", f"{year}.operating_profit"}
    try:
        value = Decimal(str(answer.get("value")))
        correct_value = value.is_finite() and value == expected
    except InvalidOperation:
        correct_value = False

    cells = answer.get("cells")
    correct_evidence = (
        isinstance(cells, list)
        and len(cells) == len(required)
        and all(isinstance(cell, str) for cell in cells)
        and set(cells) == required
    )
    return Score(correct_value, answer.get("unit") == "%", correct_evidence)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "path",
        type=Path,
        nargs="?",
        default=EXAMPLES,
        help="JSON file mapping case names to answers",
    )
    path = parser.parse_args().path
    try:
        cases = json.loads(path.read_text(encoding="utf-8"), parse_float=Decimal)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if (
        not isinstance(cases, dict)
        or not cases
        or not all(isinstance(case, dict) for case in cases.values())
    ):
        parser.error("Expected a nonempty JSON object mapping names to answer objects")

    scores = {name: score(answer) for name, answer in cases.items()}
    width = max(4, max(map(len, scores)))
    print(f"FY{YEAR} operating margin: {operating_margin(**FILING[YEAR])}%")
    print(f"{'Case':<{width}}  Value  Unit  Evidence  Overall")
    for name, result in scores.items():
        checks = (result.value, result.unit, result.evidence, result.passed)
        flags = ["PASS" if check else "FAIL" for check in checks]
        print(f"{name:<{width}}  {flags[0]:<5}  {flags[1]}  {flags[2]:<8}  {flags[3]}")

    print(f"Value only: {sum(s.value for s in scores.values())}/{len(scores)}")
    print(f"All checks: {sum(s.passed for s in scores.values())}/{len(scores)}")


if __name__ == "__main__":
    main()
