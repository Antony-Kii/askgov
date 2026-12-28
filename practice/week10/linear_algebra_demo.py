
import numpy as np

# Illustrative employee question vector
query = np.array([3, 1, 0])

# Synthetic policy document vectors
documents = np.array([
    [4, 0, 0],
    [1, 3, 0],
    [0, 0, 4]
])

policy_names = [
    "Employee Leave Policy",
    "Timekeeping Policy",
    "Device Support Policy"
]

print("=== Question Vector ===")
print(query)

print("\n=== Document Matrix ===")
print(documents)

# Dot products using matrix-vector multiplication
dot_products = documents @ query

print("\n=== Dot Products ===")
print(dot_products)

# Calculate vector magnitudes
query_norm = np.linalg.norm(query)

document_norms = np.linalg.norm(
    documents, axis=1
)

# Calculate cosine similarity
similarities = dot_products / (
    document_norms * query_norm
)

print("\n=== Cosine Similarity ===")

for name, score in zip(policy_names, similarities):
    print(f"{name}: {score:.3f}")

# Identify the most relevant document
best_match = np.argmax(similarities)

print("\n=== Best Matching Document ===")
print(policy_names[best_match])

# Matrix-matrix multiplication
queries = np.array([
    [3, 1, 0],
    [0, 0, 2]
])

print("\n=== Matrix Multiplication ===")
print(queries @ documents.T)

# Project the question onto the leave policy vector
leave_policy = documents[0]

projection = (
    np.dot(query, leave_policy)
    / np.dot(leave_policy, leave_policy)
) * leave_policy

print("\n=== Vector Projection ===")
print(projection)
