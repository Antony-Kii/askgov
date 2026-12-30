
"""TF-IDF and logistic regression question classifier."""

from collections import Counter

import numpy as np

from askgov.bm25 import tokenize


class TfidfRouteClassifier:

    def __init__(
        self,
        questions: list[str],
        routes: list[str],
    ):

        if not questions or len(questions) != len(routes):
            raise ValueError("Invalid training dataset")

        if set(routes) != {"policy", "sql"}:
            raise ValueError(
                "Training requires policy and SQL examples"
            )

        tokenized = [
            tokenize(question)
            for question in questions
        ]

        self.vocabulary = sorted({
            word
            for tokens in tokenized
            for word in tokens
        })

        if not self.vocabulary:
            raise ValueError("Training vocabulary is empty")

        total_documents = len(questions)

        self.idf = np.array([
            np.log(
                (total_documents + 1)
                / (
                    1 + sum(
                        word in tokens
                        for tokens in tokenized
                    )
                )
            ) + 1
            for word in self.vocabulary
        ])

        # Convert training questions into vectors
        X = np.array([
            self.vectorize(question)
            for question in questions
        ])

        # Policy = 0, SQL = 1
        y = np.array([
            1 if route == "sql" else 0
            for route in routes
        ], dtype=float)

        self.weights = np.zeros(
            len(self.vocabulary)
        )

        self.bias = 0.0

        learning_rate = 0.5

        epochs = 400

        regularization = 0.01

        # Train the logistic regression model
        for _ in range(epochs):

            probabilities = self.sigmoid(
                X @ self.weights + self.bias
            )

            errors = probabilities - y

            gradient_weights = (
                X.T @ errors / len(y)
                + regularization * self.weights
            )

            gradient_bias = np.mean(errors)

            self.weights -= (
                learning_rate * gradient_weights
            )

            self.bias -= (
                learning_rate * gradient_bias
            )

    @staticmethod
    def sigmoid(z):

        return np.exp(
            -np.logaddexp(0.0, -z)
        )

    def vectorize(self, text: str):

        counts = Counter(tokenize(text))

        vector = np.array([
            counts.get(word, 0)
            for word in self.vocabulary
        ], dtype=float) * self.idf

        norm = np.linalg.norm(vector)

        if norm > 0:
            vector = vector / norm

        return vector

    def predict(
        self,
        question: str,
    ) -> tuple[str, float | None]:

        vector = self.vectorize(question)

        # No recognized vocabulary
        if not np.any(vector):
            return "uncertain", None

        probability = float(
            self.sigmoid(
                vector @ self.weights + self.bias
            )
        )

        # Avoid forcing low-confidence classifications
        if 0.45 <= probability <= 0.55:
            return "uncertain", probability

        if probability > 0.55:
            return "sql", probability

        return "policy", probability
