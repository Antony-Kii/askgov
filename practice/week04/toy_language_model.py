# Week 4 - Project 5
# Home Model Lab A: Toy language model

import random
from collections import Counter


def train_model(text):
    frequencies = Counter(text.lower())
    total = sum(frequencies.values())

    probabilities = {}

    for character, count in frequencies.items():
        probabilities[character] = count / total

    return probabilities


def generate_text(probabilities, length):
    characters = list(probabilities.keys())
    weights = list(probabilities.values())

    generated = random.choices(
        characters,
        weights=weights,
        k=length
    )

    return "".join(generated)


# Training data
training_text = "Hello World"

# Train the model
model = train_model(training_text)

print("=== Character Probabilities ===")

for character, probability in model.items():
    print(f"{repr(character)}: {probability:.2%}")

# Generate new text
output = generate_text(model, 50)

print("\n=== Generated Text ===")
print(output)

print(f"\nCharacters generated: {len(output)}")
