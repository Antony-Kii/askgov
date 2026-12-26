
from pathlib import Path
from html import escape
import json
import re
import tomllib

ROOT = Path(__file__).resolve().parents[1]
CORPUS_DIR = ROOT / "corpus" / "policies"
INTRANET_DIR = ROOT / "intranet"
POLICY_DIR = INTRANET_DIR / "policies"
REGISTRY_PATH = ROOT / "corpus" / "link_registry.json"

POLICY_DIR.mkdir(parents=True, exist_ok=True)

registry = {}
index_links = []


def render_page(title, content):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>{escape(title)}</title>
    <style>
        body {{ font-family: Arial, sans-serif;
                max-width: 850px; margin: 40px auto;
                padding: 20px; line-height: 1.7; }}
        h1 {{ color: #17365d; }}
        a {{ color: #1755ac; }}
        header {{ border-bottom: 2px solid #17365d; }}
    </style>
</head>
<body>
    <header>
        <h2>MESA Employee Intranet</h2>
        <p>Synthetic AskGov Demonstration</p>
    </header>
    <main>
        <h1>{escape(title)}</h1>
        {content}
    </main>
    <footer>
        <p><a href="/index.html">Policy Home</a></p>
    </footer>
</body>
</html>
"""


for path in sorted(CORPUS_DIR.glob("*.md")):
    text = path.read_text(encoding="utf-8")

    if not text.startswith("+++\n"):
        raise ValueError(f"Missing metadata: {path.name}")

    header, body = text[4:].split("\n+++\n", 1)
    metadata = tomllib.loads(header)

    doc_id = metadata["doc_id"]

    if not re.fullmatch(r"[a-z0-9-]+", doc_id):
        raise ValueError(f"Invalid document ID: {doc_id}")

    if doc_id != path.stem or doc_id in registry:
        raise ValueError(f"Document ID conflict: {doc_id}")

    expected_url = (
        f"http://127.0.0.1:8001/policies/{doc_id}.html"
    )

    if metadata["source_url"] != expected_url:
        raise ValueError(f"Invalid source URL: {doc_id}")

    if metadata["acl_tier"] != "employee":
        raise ValueError(
            f"Document cannot be published to the demo: {doc_id}"
        )

    registry[doc_id] = {
        **metadata,
        "source_path": path.relative_to(ROOT).as_posix()
    }

    paragraphs = []

    for line in body.splitlines():
        line = line.strip()

        if not line or line.startswith("# "):
            continue

        line = line.removeprefix("> ")
        paragraphs.append(f"<p>{escape(line)}</p>")

    page_content = "\n".join(paragraphs)

    page_content += (
        f"<p>Owner: {escape(metadata['owner'])}</p>"
        f"<p>Version: {escape(metadata['version'])}</p>"
        f"<p>Effective date: "
        f"{escape(metadata['effective_date'])}</p>"
    )

    output = POLICY_DIR / f"{doc_id}.html"

    output.write_text(
        render_page(metadata["title"], page_content),
        encoding="utf-8"
    )

    index_links.append(
        f'<li><a href="/policies/{doc_id}.html">'
        f'{escape(metadata["title"])}</a></li>'
    )

    print(f"REGISTERED: {doc_id}")

REGISTRY_PATH.write_text(
    json.dumps(
        {"version": "1.0", "links": registry},
        indent=4
    ) + "\n",
    encoding="utf-8"
)

index_content = (
    "<p>Select an employee policy below.</p>"
    "<ul>" + "\n".join(index_links) + "</ul>"
)

(INTRANET_DIR / "index.html").write_text(
    render_page("Employee Policy Directory", index_content),
    encoding="utf-8"
)

print(f"\nRegistered documents: {len(registry)}")
print(f"Link registry: {REGISTRY_PATH}")
print(f"Intranet directory: {INTRANET_DIR}")
