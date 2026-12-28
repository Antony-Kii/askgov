
from askgov.evaluation_metrics import score_predictions


# Synthetic reference questions
references = [
    {
        "id": "demo_001",
        "route": "policy",
        "expected_source": "it-password-reset",
        "expected_link": (
            "http://127.0.0.1:8001/policies/it-password-reset.html"
        ),
        "expected": "Use the password reset portal.",
    },
    {
        "id": "demo_002",
        "route": "policy",
        "expected_source": "hr-leave",
        "expected_link": (
            "http://127.0.0.1:8001/policies/hr-leave.html"
        ),
        "expected": "Submit a leave request.",
    },
    {
        "id": "demo_003",
        "route": "sql",
        "expected_method": "POST",
        "expected_link": "http://127.0.0.1:8000/query",
        "expected": [{"ticket_count": 12}],
    },
    {
        "id": "demo_004",
        "route": "sql",
        "expected_method": "POST",
        "expected_link": "http://127.0.0.1:8000/query",
        "expected": [{"request_count": 8}],
    },
]


# Simulated AskGov predictions
predictions = {
    "demo_001": {
        "retrieved_sources": [
            "it-device-support",
            "it-password-reset",
        ],
        "retrieved_links": [
            "http://127.0.0.1:8001/policies/it-password-reset.html",
        ],
        "answer": "Use the password reset portal.",
    },
    "demo_002": {
        "retrieved_sources": [
            "hr-benefits",
            "hr-timekeeping",
        ],
        "retrieved_links": [
            "http://127.0.0.1:8001/policies/hr-benefits.html",
        ],
        "answer": "Contact the IT department.",
    },
    "demo_003": {
        "answer": [{"ticket_count": 12}],
        "tool": {
            "method": "POST",
            "url": "http://127.0.0.1:8000/query",
            "result": [{"ticket_count": 12}],
        },
    },
    "demo_004": {
        "answer": [{"request_count": 5}],
        "tool": {
            "method": "POST",
            "url": "http://127.0.0.1:8000/query",
            "result": [{"request_count": 5}],
        },
    },
}


results = score_predictions(references, predictions)

print("=== AskGov Evaluation Summary ===")

for name, metric in results.items():
    if metric.rate is None:
        print(f"{name}: N/A")
    else:
        print(
            f"{name}: {metric.rate:.1%} "
            f"({metric.correct}/{metric.total})"
        )
