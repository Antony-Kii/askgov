"""Expand the AskGov Week 11 development evaluation dataset."""

import argparse
import json
from collections import Counter
from pathlib import Path

from askgov.bm25 import tokenize


ROOT = Path(__file__).resolve().parents[1]

EVAL_FILE = ROOT / "eval" / "dev.jsonl"
TRAINING_FILE = ROOT / "data" / "route_training.jsonl"


# Alternative formulations of the original 50 questions.
# Each question retains its original reference answer.

NEW_QUESTIONS = [
    # SQL questions: gold_051 through gold_070

    "Break down incident counts by their current status.",
    "Show the number of open incidents for each priority level.",
    "Provide a count of service requests grouped by status.",
    "What is the count of open incidents with priority 1 or 2?",
    "Give me the overall incident count.",
    "What is the current open incident count?",
    "What is the count of incidents in the new state?",
    "Show the number of incidents marked in progress.",
    "Provide the count of incidents marked as resolved.",
    "What is the current count of closed incidents?",
    "Count all incidents that are either closed or resolved.",
    "Show the number of priority 1 incidents still open.",
    "What is the count of active priority 2 incidents?",
    "Give me the number of open incidents with priority 3.",
    "What is the current open priority 4 incident count?",
    "Count the priority 5 incidents that remain open.",
    "Provide the overall count of service requests.",
    "What is the number of requests still pending?",
    "Give me the count of approved service requests.",
    "Show the number of completed service requests.",

    # Policy questions: gold_071 through gold_100

    # IT - Password reset
    "Which portal should I use to reset a forgotten password?",
    "Who can assist when the password reset portal does not work?",

    # IT - Software requests
    "Which system should employees use to request software?",
    "Am I permitted to install unauthorized applications on an agency computer?",

    # IT - Incident reporting
    "How quickly must a suspected cyber incident be reported?",
    "What description should be provided when reporting an incident?",

    # IT - Device support
    "Who provides technical assistance for government-managed laptops?",
    "Which asset identifier must I supply when requesting help with a device?",

    # HR - Leave
    "Which system handles employee requests for time off?",
    "Do I need my supervisor's approval before taking planned leave?",

    # HR - Benefits
    "Which portal contains information about staff benefits?",
    "Which department handles individual benefits eligibility inquiries?",

    # HR - Timekeeping
    "What is the deadline for completing my timecard?",
    "Who is responsible for reviewing and certifying staff timesheets?",

    # HR - Employee records
    "Which portal allows staff to access their own personnel files?",
    "Is authorization needed to view a coworker's personnel records?",

    # Telework - Eligibility
    "What factors determine whether an employee qualifies for telework?",
    "What agreement is necessary before beginning regular telework?",

    # Telework - Agreements
    "Which workplace locations and scheduling details belong in a telework agreement?",
    "When should an existing telework agreement be reviewed?",

    # Telework - Equipment
    "What type of equipment is permitted for official telework?",
    "Where should employees report problems with their remote work equipment?",

    # Telework - Security
    "What safeguards are required for accessing protected agency systems remotely?",
    "Must employees use multifactor authentication for protected remote resources?",

    # Training - Mandatory
    "What deadlines apply to assigned mandatory training courses?",
    "Who oversees employee completion of required training?",

    # Training - Development
    "Through whom should staff request professional development opportunities?",
    "Do funded training courses require approval before enrollment?",

    # Training - Records
    "Which system contains my completed training history?",
    "Which office handles missing training completion records?",
]


def load_jsonl(path):
    return [
        json.loads(line)
        for line in path.read_text(
            encoding="utf-8"
        ).splitlines()
        if line.strip()
    ]


def normalize(question):
    return " ".join(tokenize(question))


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--apply",
        action="store_true",
        help="Write the expanded dataset after validation."
    )

    args = parser.parse_args()

    original = load_jsonl(EVAL_FILE)
    training = load_jsonl(TRAINING_FILE)

    # Protect the existing evaluation dataset.
    if len(original) != 50:
        raise ValueError(
            "Expected exactly 50 original evaluation questions."
        )

    expected_ids = [
        f"gold_{i:03d}"
        for i in range(1, 51)
    ]

    if [item["id"] for item in original] != expected_ids:
        raise ValueError(
            "Unexpected original IDs or record order."
        )

    if len(NEW_QUESTIONS) != 50:
        raise ValueError("Expected 50 new questions.")

    # Preserve each original reference.
    new_items = []

    for index, (reference, question) in enumerate(
        zip(original, NEW_QUESTIONS),
        start=51
    ):
        new_item = {
            **reference,
            "id": f"gold_{index:03d}",
            "question": question,
        }

        new_items.append(new_item)

    expanded = original + new_items

    # Validate question uniqueness.
    questions = [
        normalize(item["question"])
        for item in expanded
    ]

    if len(set(questions)) != 100:
        raise ValueError("Duplicate evaluation questions.")

    # Protect against exact training/evaluation overlap.
    training_questions = {
        normalize(item["question"])
        for item in training
    }

    overlap = set(questions) & training_questions

    if overlap:
        raise ValueError(
            f"Training/evaluation overlap: {overlap}"
        )

    route_counts = Counter(
        item["route"]
        for item in expanded
    )

    if route_counts != {"sql": 40, "policy": 60}:
        raise ValueError("Unexpected route distribution.")

    policy_counts = Counter(
        item["expected_source"]
        for item in expanded
        if item["route"] == "policy"
    )

    if (
        len(policy_counts) != 15
        or any(count != 4 for count in policy_counts.values())
    ):
        raise ValueError(
            "Expected four questions per policy document."
        )

    print("=== Week 11 Dataset Expansion ===")
    print(f"Original questions: {len(original)}")
    print(f"New questions: {len(new_items)}")
    print(f"Total questions: {len(expanded)}")
    print(f"SQL questions: {route_counts['sql']}")
    print(f"Policy questions: {route_counts['policy']}")
    print(f"Policy documents: {len(policy_counts)}")
    print("Questions per policy: 4")
    print(f"Unique questions: {len(set(questions))}")
    print(f"Training/evaluation overlap: {len(overlap)}")

    if args.apply:
        # Preserve all original lines.
        original_bytes = EVAL_FILE.read_bytes()

        if not original_bytes.endswith(b"\n"):
            original_bytes += b"\n"

        additions = "".join(
            json.dumps(item) + "\n"
            for item in new_items
        ).encode("utf-8")

        temp_file = EVAL_FILE.with_suffix(".jsonl.tmp")

        with temp_file.open("xb") as file:
            file.write(original_bytes + additions)

        temp_file.replace(EVAL_FILE)

        print("\nDataset expansion completed.")

    else:
        print("\nDry run successful.")
        print("No files modified.")


if __name__ == "__main__":
    main()
