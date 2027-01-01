"""Build and verify the Week 12 Lab B notebook."""

from pathlib import Path
import hashlib

import nbformat

from nbclient import NotebookClient
import json

from jupyter_client import AsyncKernelManager

ROOT = Path(__file__).resolve().parents[1]

LAB_DIR = ROOT / "practice" / "week12"

NOTEBOOK = LAB_DIR / "lab_b.ipynb"

PLOT = LAB_DIR / "next_character_loss.svg"


def build_notebook():

    notebook = nbformat.v4.new_notebook()

    notebook.cells = [

        nbformat.v4.new_markdown_cell(
            "# AskGov Lab B\n"
            "## Transformers, Tokenization and Learning\n"
            "Week 12 — AI Engineer Roadmap"
        ),

        nbformat.v4.new_code_cell(
            "import runpy\n"
            "from IPython.display import SVG, display"
        ),

        nbformat.v4.new_markdown_cell(
            "## 1. Byte Pair Encoding"
        ),

        nbformat.v4.new_code_cell(
            '_ = runpy.run_path('
            '"bpe_tokenizer_demo.py", '
            'run_name="__main__")'
        ),

        nbformat.v4.new_markdown_cell(
            "## 2. Scaled Dot-Product Self-Attention"
        ),

        nbformat.v4.new_code_cell(
            '_ = runpy.run_path('
            '"self_attention_demo.py", '
            'run_name="__main__")'
        ),

        nbformat.v4.new_markdown_cell(
            "## 3. Next-Character Prediction\n"
            "The model uses a fixed random seed of 42."
        ),

        nbformat.v4.new_code_cell(
            '_ = runpy.run_path('
            '"next_character_demo.py", '
            'run_name="__main__")'
        ),

        nbformat.v4.new_markdown_cell(
            "## 4. Training and Validation Learning Curve"
        ),

        nbformat.v4.new_code_cell(
            'display(SVG(filename="next_character_loss.svg"))'
        ),
    ]

    return notebook


def execute_notebook():

    notebook = build_notebook()

    manager = AsyncKernelManager(
        kernel_name="python3",
        transport="tcp",
        ip="127.0.0.1",
        transport_encryption="required",
    )

    def verify_encryption(notebook):

        connection = json.loads(
            Path(manager.connection_file).read_text()
        )

        if not (
            connection.get("curve_publickey")
            and connection.get("curve_secretkey")
        ):
            raise RuntimeError(
                "Kernel encryption keys are missing"
            )

        print("Kernel TCP encryption verification: PASSED")

    client = NotebookClient(
        notebook,
        km=manager,
        timeout=120,
        on_notebook_start=verify_encryption,
        resources={
            "metadata": {
                "path": str(LAB_DIR)
            }
        },
    )

    client.execute(cleanup_kc=True)

    outputs = [
        output["text"]
        for cell in notebook.cells
        for output in cell.get("outputs", [])
        if output["output_type"] == "stream"
    ]

    plot_hash = hashlib.sha256(
        PLOT.read_bytes()
    ).hexdigest()

    return notebook, outputs, plot_hash


def main():

    print("=== Lab B Reproducibility Verification ===")

    print("Executing notebook: Run 1")

    _, outputs1, hash1 = execute_notebook()

    print("Executing notebook: Run 2")

    notebook, outputs2, hash2 = execute_notebook()

    assert outputs1 == outputs2
    assert hash1 == hash2

    nbformat.write(notebook, NOTEBOOK)

    print("\nFixed-seed output comparison: PASSED")
    print("Learning curve comparison: PASSED")

    print(f"\nNotebook saved: {NOTEBOOK}")
    print(f"Learning curve SHA-256: {hash2}")

    print("\nLab B reproducibility verification passed.")


if __name__ == "__main__":
    main()
