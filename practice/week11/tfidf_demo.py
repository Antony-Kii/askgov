
import math

import numpy as np


# Synthetic AskGov policy documents
documents = [
    "employee leave request annual leave",
    "employee password reset account",
    "employee device support request",
]

policy_names = [
    "Employee Leave Policy",
    "Password Reset Policy",
    "Device Support Policy",
]

query = "employee leave request"


# Step 1: Tokenization
tokenized_documents = [
    document.lower().split()
    for document in documents
]


# Step 2: Build the vocabulary
vocabulary = sorted({
    word
    for document in tokenized_documents
    for word in document
})


# Step 3: Calculate inverse document frequency
total_documents = len(documents)

idf = {}

for word in vocabulary:
    document_frequency = sum(
        word in document
        for document in tokenized_documents
    )

    idf[word] = (
        math.log(
            (total_documents + 1)
            / (document_frequency + 1)
        ) + 1
    )


# Step 4: Convert text into TF-IDF vectors
def create_tfidf_vector(text):
    tokens = text.lower().split()

    return np.array([
        tokens.count(word) * idf[word]
        for word in vocabulary
    ])


document_vectors = np.array([
    create_tfidf_vector(document)
    for document in documents
])

query_vector = create_tfidf_vector(query)


# Step 5: Calculate cosine similarity
similarities = (
    document_vectors @ query_vector
) / (
    np.linalg.norm(document_vectors, axis=1)
    * np.linalg.norm(query_vector)
)


# Display results
print("=== Vocabulary ===")
print(vocabulary)

print("\n=== Inverse Document Frequency ===")

for word, score in idf.items():
    print(f"{word}: {score:.3f}")

print("\n=== TF-IDF Document Vectors ===")
print(np.round(document_vectors, 3))

print("\n=== Document Similarity Ranking ===")

ranked_results = sorted(
    zip(policy_names, similarities),
    key=lambda item: item[1],
    reverse=True,
)

for name, score in ranked_results:
    print(f"{name}: {score:.3f}")

print("\n=== Best Matching Policy ===")
print(ranked_results[0][0])
