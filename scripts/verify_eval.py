import json
from pathlib import Path

from askgov.query_runner import QueryRunner


ROOT = Path(__file__).resolve().parents[1]
DATABASE = ROOT / "data" / "askgov.sqlite"
EVAL_FILE = ROOT / "eval" / "dev.jsonl"


def main():
    runner = QueryRunner(DATABASE)

    items = [
        json.loads(line)
        for line in EVAL_FILE.read_text().splitlines()
        if line.strip()
    ]

    if len({item["id"] for item in items}) != len(items):
        raise ValueError("Duplicate evaluation IDs")

    if any(
        item.get("route", "sql") not in {"sql", "policy"}
        for item in items
    ):
        raise ValueError("Unknown evaluation route")

    items = [
        item for item in items
        if item.get("route", "sql") == "sql"
    ]

    if len(items) != 20:
        raise ValueError("Expected exactly 20 SQL evaluation items")

    passed = 0
    failed = 0

    for item in items:
        expected = [
            tuple(row.values())
            for row in item["expected"]
        ]

        try:
            actual = runner.run_query(item["sql"])

            if actual == expected:
                passed += 1
                print(f"PASS: {item['id']}")

            else:
                failed += 1
                print(f"FAIL: {item['id']}")
                print(f"  Expected: {expected}")
                print(f"  Actual:   {actual}")

        except Exception as error:
            failed += 1
            print(f"ERROR: {item['id']} - {error}")

    print("\nSQL Evaluation Summary")
    print(f"Total:    {len(items)}")
    print(f"Passed:   {passed}")
    print(f"Failed:   {failed}")
    print(f"Accuracy: {passed / len(items):.1%}")

    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
