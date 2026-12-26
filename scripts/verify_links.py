
from pathlib import Path
from html import escape
import json
import re

import httpx

ROOT = Path(__file__).resolve().parents[1]

registry_path = ROOT / "corpus" / "link_registry.json"

registry = json.loads(
    registry_path.read_text(encoding="utf-8")
)

links = registry["links"]

passed = 0
failed = 0

if not links:
    raise SystemExit("ERROR: Link registry is empty.")

with httpx.Client(
    timeout=5.0,
    follow_redirects=False,
    trust_env=False
) as client:

    for doc_id, metadata in links.items():
        url = metadata["source_url"]

        expected_url = (
            f"http://127.0.0.1:8001/policies/{doc_id}.html"
        )

        if (
            not re.fullmatch(r"[a-z0-9-]+", doc_id)
            or url != expected_url
        ):
            print(f"FAIL: {doc_id} - Unapproved URL")
            failed += 1
            continue

        try:
            response = client.get(url)

            expected_title = (
                f"<h1>{escape(metadata['title'])}</h1>"
            )

            if (
                response.status_code == 200
                and expected_title in response.text
            ):
                print(f"PASS: {doc_id}")
                passed += 1

            else:
                print(
                    f"FAIL: {doc_id} - "
                    f"HTTP {response.status_code} "
                    "or unexpected page content"
                )
                failed += 1

        except httpx.HTTPError as error:
            print(f"ERROR: {doc_id} - {error}")
            failed += 1

total = len(links)

print("\n=== Link Verification Summary ===")
print("Total:", total)
print("Passed:", passed)
print("Failed:", failed)
print(f"Success rate: {passed / total * 100:.1f}%")

raise SystemExit(1 if failed else 0)
