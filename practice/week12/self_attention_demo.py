"""Demonstrate scaled dot-product self-attention."""

import numpy as np


np.set_printoptions(
    precision=4,
    suppress=True
)


# Three synthetic input tokens.
tokens = [
    "annual",
    "leave",
    "request"
]


# Illustrative two-dimensional embeddings.
X = np.array([
    [1.0, 0.0],
    [1.0, 1.0],
    [0.0, 1.0]
])


# Illustrative projection matrices.
W_Q = np.array([
    [1.0, 0.0],
    [0.0, 1.0]
])

W_K = np.array([
    [1.0, 0.0],
    [0.0, 1.0]
])

W_V = np.array([
    [1.0, 0.0],
    [0.0, 2.0]
])


# Generate queries, keys and values.
Q = X @ W_Q
K = X @ W_K
V = X @ W_V


print("=== Input Tokens ===")
print(tokens)

print("\n=== Input Embeddings ===")
print(X)

print("\n=== Query Matrix ===")
print(Q)

print("\n=== Key Matrix ===")
print(K)

print("\n=== Value Matrix ===")
print(V)


# Calculate attention scores.
scores = Q @ K.T

print("\n=== Raw Attention Scores ===")
print(scores)


# Scale scores to stabilize attention.
d_k = K.shape[1]

scaled_scores = scores / np.sqrt(d_k)

print("\n=== Scaled Attention Scores ===")
print(scaled_scores)


def softmax(matrix):
    shifted = matrix - np.max(
        matrix,
        axis=1,
        keepdims=True
    )

    exponentials = np.exp(shifted)

    return exponentials / np.sum(
        exponentials,
        axis=1,
        keepdims=True
    )


# Convert scores into attention weights.
attention_weights = softmax(scaled_scores)

print("\n=== Attention Weights ===")
print(attention_weights)

print("\n=== Attention Weight Row Sums ===")
print(attention_weights.sum(axis=1))


# Produce context-aware representations.
output = attention_weights @ V

print("\n=== Self-Attention Output ===")
print(output)


# Prevent tokens from attending to future tokens.
causal_mask = np.triu(
    np.ones_like(scores, dtype=bool),
    k=1
)

masked_scores = np.where(
    causal_mask,
    -np.inf,
    scaled_scores
)

causal_weights = softmax(masked_scores)

print("\n=== Causal Attention Weights ===")
print(causal_weights)

print("\n=== Causal Attention Output ===")
print(causal_weights @ V)


# Verify mathematical properties.
assert np.allclose(
    attention_weights.sum(axis=1),
    1.0
)

assert np.allclose(
    causal_weights.sum(axis=1),
    1.0
)

assert np.allclose(
    causal_weights[causal_mask],
    0.0
)

print("\nSelf-attention verification passed.")
