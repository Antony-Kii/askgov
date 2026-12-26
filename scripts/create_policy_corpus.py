
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
CORPUS_DIR = ROOT / "corpus" / "policies"

CORPUS_DIR.mkdir(parents=True, exist_ok=True)

POLICIES = [
    (
        "it-password-reset",
        "Password Reset Policy",
        "IT",
        "Office of Information Technology",
        "Employees must use the approved self-service password "
        "reset portal. If self-service fails, contact the IT "
        "Service Desk. Employees must never share passwords."
    ),
    (
        "it-software-requests",
        "Software Request Policy",
        "IT",
        "Office of Information Technology",
        "Employees must submit software requests through the "
        "IT service catalog. Unapproved software must not be "
        "installed on agency-managed devices."
    ),
    (
        "it-incident-reporting",
        "IT Incident Reporting Policy",
        "IT",
        "Office of Information Technology",
        "Employees must report suspected cybersecurity "
        "incidents immediately to the IT Service Desk. "
        "Include a description of the observed issue."
    ),
    (
        "it-device-support",
        "Device Support Policy",
        "IT",
        "Office of Information Technology",
        "Agency-managed device support is available through "
        "the IT Service Desk. Employees must provide their "
        "asset identifier when requesting device support."
    ),
    (
        "hr-leave",
        "Employee Leave Policy",
        "HR",
        "Human Resources",
        "Employees must submit leave requests through the "
        "designated leave management system. Planned leave "
        "requires supervisory approval."
    ),
    (
        "hr-benefits",
        "Employee Benefits Policy",
        "HR",
        "Human Resources",
        "Employees can access benefits information through "
        "the employee benefits portal. Questions about "
        "individual eligibility must be directed to HR."
    ),
    (
        "hr-timekeeping",
        "Timekeeping Policy",
        "HR",
        "Human Resources",
        "Employees must complete their timecards by the end "
        "of each pay period. Supervisors are responsible "
        "for reviewing and certifying timecards."
    ),
    (
        "hr-employee-records",
        "Employee Records Policy",
        "HR",
        "Human Resources",
        "Employees may access their own personnel records "
        "through the authorized personnel records portal. "
        "Access to another employee's records is prohibited "
        "without appropriate authorization."
    ),
    (
        "telework-eligibility",
        "Telework Eligibility Policy",
        "Telework",
        "Human Resources",
        "Telework eligibility depends on position duties "
        "and supervisory approval. Employees must complete "
        "an approved agreement before recurring telework."
    ),
    (
        "telework-agreements",
        "Telework Agreement Policy",
        "Telework",
        "Human Resources",
        "Telework agreements must identify approved work "
        "locations and schedules. Agreements must be "
        "reviewed annually and when arrangements change."
    ),
    (
        "telework-equipment",
        "Telework Equipment Policy",
        "Telework",
        "Office of Information Technology",
        "Employees must use approved agency-managed "
        "equipment for official telework activities. "
        "Equipment problems must be reported to IT."
    ),
    (
        "telework-security",
        "Remote Work Security Policy",
        "Telework",
        "Office of Information Technology",
        "Employees must use approved secure remote access "
        "methods and multifactor authentication when "
        "accessing protected agency resources remotely."
    ),
    (
        "training-mandatory",
        "Mandatory Training Policy",
        "Training",
        "Learning and Development",
        "Employees must complete assigned mandatory training "
        "by the deadlines recorded in the learning management "
        "system. Supervisors monitor completion status."
    ),
    (
        "training-development",
        "Professional Development Policy",
        "Training",
        "Learning and Development",
        "Employees may request professional development "
        "through their supervisors. Training requiring "
        "funding must receive approval before registration."
    ),
    (
        "training-records",
        "Training Records Policy",
        "Training",
        "Learning and Development",
        "Employees may view their own training history in "
        "the learning management system. Missing completion "
        "records must be reported to Learning and Development."
    ),
]

created = 0

for doc_id, title, category, owner, body in POLICIES:
    metadata = {
        "doc_id": doc_id,
        "title": title,
        "category": category,
        "source_url": (
            f"http://127.0.0.1:8001/policies/{doc_id}.html"
        ),
        "owner": owner,
        "acl_tier": "employee",
        "effective_date": "2026-12-26",
        "version": "1.0",
    }

    frontmatter = "\n".join(
        f"{key} = {json.dumps(value)}"
        for key, value in metadata.items()
    )

    content = (
        f"+++\n{frontmatter}\n+++\n\n"
        f"# {title}\n\n"
        "> Synthetic MESA policy for AskGov demonstration only.\n\n"
        f"{body}\n"
    )

    path = CORPUS_DIR / f"{doc_id}.md"

    if path.exists():
        print(f"SKIPPED: {path.name} already exists")
        continue

    path.write_text(content, encoding="utf-8")
    created += 1

    print(f"CREATED: {path.name}")

print(f"\nNew policy documents created: {created}")
print(f"Corpus directory: {CORPUS_DIR}")
