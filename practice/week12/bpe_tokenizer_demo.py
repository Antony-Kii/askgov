"""Demonstrate byte-level Byte Pair Encoding."""

from collections import Counter


def merge_pair(tokens, pair, new_token):
    result = []
    i = 0

    while i < len(tokens):
        if (
            i + 1 < len(tokens)
            and (tokens[i], tokens[i + 1]) == pair
        ):
            result.append(new_token)
            i += 2
        else:
            result.append(tokens[i])
            i += 1

    return result


# Synthetic training text
training_text = (
    "leave leave leave "
    "policy policy policy "
    "request request request"
)

# Convert text into UTF-8 bytes.
tokens = list(training_text.encode("utf-8"))

original_token_count = len(tokens)

# Start with all 256 possible byte values.
vocabulary = {
    i: bytes([i])
    for i in range(256)
}

merges = {}

print("=== Original Text ===")
print(training_text)

print("\n=== Original Byte Tokens ===")
print(tokens)

print("\n=== Learning BPE Merges ===")

number_of_merges = 10

for step in range(number_of_merges):

    pair_counts = Counter(
        zip(tokens, tokens[1:])
    )

    if not pair_counts:
        break

    # Select the most frequent pair.
    # Break ties deterministically.
    best_pair = min(
        pair_counts,
        key=lambda pair: (
            -pair_counts[pair],
            pair
        )
    )

    frequency = pair_counts[best_pair]

    if frequency < 2:
        break

    new_token = len(vocabulary)

    vocabulary[new_token] = (
        vocabulary[best_pair[0]]
        + vocabulary[best_pair[1]]
    )

    merges[best_pair] = new_token

    tokens = merge_pair(
        tokens,
        best_pair,
        new_token
    )

    print(
        f"Merge {step + 1}: "
        f"{best_pair} -> {new_token}, "
        f"frequency={frequency}, "
        f"bytes={vocabulary[new_token]!r}"
    )


def encode(text):
    encoded = list(text.encode("utf-8"))

    for pair, new_token in merges.items():
        encoded = merge_pair(
            encoded,
            pair,
            new_token
        )

    return encoded


def decode(token_ids):
    decoded_bytes = b"".join(
        vocabulary[token_id]
        for token_id in token_ids
    )

    return decoded_bytes.decode("utf-8")


print("\n=== Training Text Compression ===")

print(
    f"Original tokens: {original_token_count}"
)

print(f"BPE tokens: {len(tokens)}")

print(f"Vocabulary size: {len(vocabulary)}")

reduction = (
    1 - len(tokens) / original_token_count
)

print(f"Token count reduction: {reduction:.1%}")


# Test the tokenizer on a new sentence.
new_text = "annual leave request"

encoded = encode(new_text)
decoded = decode(encoded)

print("\n=== Encoding New Text ===")
print(f"Input: {new_text}")
print(f"Token IDs: {encoded}")
print(f"Decoded text: {decoded}")

assert decoded == new_text

print("\nBPE round-trip verification passed.")
