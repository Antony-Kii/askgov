
from askgov.bm25 import BM25Index


documents = {
    "Employee Leave Policy": (
        "employee leave request annual leave"
    ),
    "Password Reset Policy": (
        "employee password reset account"
    ),
    "Device Support Policy": (
        "employee device support request"
    ),
}


index = BM25Index(documents)

query = "employee leave request"

print("=== BM25 Configuration ===")
print(f"k1: {index.k1}")
print(f"b: {index.b}")

print(
    f"Average document length: "
    f"{index.average_document_length:.2f}"
)

print("\n=== Query ===")
print(query)

print("\n=== BM25 Document Ranking ===")

results = index.search(query, top_k=3)

for name, score in results:
    print(f"{name}: {score:.3f}")

print("\n=== Best Matching Policy ===")

if results:
    print(results[0][0])
else:
    print("No matching documents found")


print("\n=== Unknown Query Test ===")

unknown_results = index.search("spaceship")

print(unknown_results)
