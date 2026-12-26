
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
EVAL_FILE = ROOT / "eval" / "dev.jsonl"
REGISTRY_FILE = ROOT / "corpus" / "link_registry.json"

registry = json.loads(
    REGISTRY_FILE.read_text(encoding="utf-8")
)["links"]

existing = [
    json.loads(line)
    for line in EVAL_FILE.read_text(
        encoding="utf-8"
    ).splitlines()
    if line.strip()
]

if len(existing) != 20:
    raise SystemExit(
        "Expected the original 20 SQL records. "
        "No changes made."
    )

# Preserve the existing SQL questions and answers.
for item in existing:
    item["route"] = "sql"
    item["expected_source"] = "data/askgov.sqlite"
    item["expected_link"] = "http://127.0.0.1:8000/query"
    item["expected_method"] = "POST"

questions = [
    (
        "it-password-reset",
        "How do I reset my password?",
        "Employees must use the approved self-service password reset portal."
    ),
    (
        "it-password-reset",
        "Who do I contact if password self-service fails?",
        "If self-service fails, contact the IT Service Desk."
    ),
    (
        "it-software-requests",
        "Where do I request new software?",
        "Employees must submit software requests through the IT service catalog."
    ),
    (
        "it-software-requests",
        "Can I install software that has not been approved?",
        "Unapproved software must not be installed on agency-managed devices."
    ),
    (
        "it-incident-reporting",
        "When should I report a suspected cybersecurity incident?",
        "Employees must report suspected cybersecurity incidents immediately to the IT Service Desk."
    ),
    (
        "it-incident-reporting",
        "What information should I include in an incident report?",
        "Include a description of the observed issue."
    ),
    (
        "it-device-support",
        "Where can I get help with my agency laptop?",
        "Agency-managed device support is available through the IT Service Desk."
    ),
    (
        "it-device-support",
        "What identifier is required when requesting device support?",
        "Employees must provide their asset identifier when requesting device support."
    ),
    (
        "hr-leave",
        "Where should I submit a leave request?",
        "Employees must submit leave requests through the designated leave management system."
    ),
    (
        "hr-leave",
        "Does planned leave require approval?",
        "Planned leave requires supervisory approval."
    ),
    (
        "hr-benefits",
        "Where can I find employee benefits information?",
        "Employees can access benefits information through the employee benefits portal."
    ),
    (
        "hr-benefits",
        "Who answers questions about my benefits eligibility?",
        "Questions about individual eligibility must be directed to HR."
    ),
    (
        "hr-timekeeping",
        "When are employee timecards due?",
        "Employees must complete their timecards by the end of each pay period."
    ),
    (
        "hr-timekeeping",
        "Who certifies employee timecards?",
        "Supervisors are responsible for reviewing and certifying timecards."
    ),
    (
        "hr-employee-records",
        "Where can I view my own personnel records?",
        "Employees may access their own personnel records through the authorized personnel records portal."
    ),
    (
        "hr-employee-records",
        "Can I access another employee's personnel records?",
        "Access to another employee's records is prohibited without appropriate authorization."
    ),
    (
        "telework-eligibility",
        "What determines eligibility for telework?",
        "Telework eligibility depends on position duties and supervisory approval."
    ),
    (
        "telework-eligibility",
        "What must I complete before recurring telework?",
        "Employees must complete an approved agreement before recurring telework."
    ),
    (
        "telework-agreements",
        "What must a telework agreement identify?",
        "Telework agreements must identify approved work locations and schedules."
    ),
    (
        "telework-agreements",
        "How often must my telework agreement be reviewed?",
        "Agreements must be reviewed annually and when arrangements change."
    ),
    (
        "telework-equipment",
        "What equipment should I use when teleworking?",
        "Employees must use approved agency-managed equipment for official telework activities."
    ),
    (
        "telework-equipment",
        "Who should I contact about telework equipment problems?",
        "Equipment problems must be reported to IT."
    ),
    (
        "telework-security",
        "What security requirements apply when accessing protected resources remotely?",
        "Employees must use approved secure remote access methods and multifactor authentication when accessing protected agency resources remotely."
    ),
    (
        "telework-security",
        "Is multifactor authentication required for remote access to protected agency resources?",
        "Employees must use approved secure remote access methods and multifactor authentication when accessing protected agency resources remotely."
    ),
    (
        "training-mandatory",
        "When must I complete mandatory training?",
        "Employees must complete assigned mandatory training by the deadlines recorded in the learning management system."
    ),
    (
        "training-mandatory",
        "Who monitors mandatory training completion?",
        "Supervisors monitor completion status."
    ),
    (
        "training-development",
        "How can I request professional development?",
        "Employees may request professional development through their supervisors."
    ),
    (
        "training-development",
        "When must funded training be approved?",
        "Training requiring funding must receive approval before registration."
    ),
    (
        "training-records",
        "Where can I view my training history?",
        "Employees may view their own training history in the learning management system."
    ),
    (
        "training-records",
        "Who should I notify about missing training records?",
        "Missing completion records must be reported to Learning and Development."
    ),
]

new_items = []

for index, (doc_id, question, answer) in enumerate(
    questions, start=21
):
    metadata = registry[doc_id]

    new_items.append({
        "id": f"gold_{index:03d}",
        "route": "policy",
        "question": question,
        "expected_source": doc_id,
        "expected_link": metadata["source_url"],
        "expected_method": "GET",
        "expected": answer,
    })

combined = existing + new_items

if len(combined) != 50:
    raise ValueError("Expected 50 evaluation records")

if len({item["id"] for item in combined}) != len(combined):
    raise ValueError("Duplicate evaluation IDs")

temporary_file = EVAL_FILE.with_suffix(".jsonl.tmp")

temporary_file.write_text(
    "".join(
        json.dumps(item) + "\n"
        for item in combined
    ),
    encoding="utf-8"
)

temporary_file.replace(EVAL_FILE)

print("Original SQL questions:", len(existing))
print("New policy questions:", len(new_items))
print("Total evaluation questions:", len(combined))
print("Evaluation dataset updated successfully.")
