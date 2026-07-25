"""
train_model.py

This file trains the transaction categorization model for PacerML.

The model uses transaction descriptions to predict spending categories such as
food, transportation, shopping, utilities, entertainment, subscriptions, income,
healthcare, housing, and savings.

The baseline implementation uses TF-IDF text features and Logistic Regression.
The trained pipeline and model metadata are saved for later inference,
documentation, and model version tracking.
"""

import json
import os
from datetime import datetime, timezone
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from preprocess import preprocess_transactions


# Path to the sample training dataset.
DATA_PATH = "data/sample_transactions.csv"

# Path where the trained model will be saved.
MODEL_PATH = "models/category_model.pkl"

# Path where the model metadata will be saved.
METADATA_PATH = "models/model_metadata.json"


def train_category_model(data_path: str = DATA_PATH) -> Pipeline:
    """
    Train and save the transaction categorization model.

    Parameters:
        data_path (str): Path to the transaction CSV file.

    Returns:
        Pipeline: The trained scikit-learn pipeline.
    """

    # Load and clean the transaction dataset.
    df = preprocess_transactions(data_path)

    # Transaction descriptions are the model inputs.
    X = df["description"]

    # Categories are the prediction targets.
    y = df["category"]

    # Split the dataset into training and testing sets.
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y,
    )

    # Create the text-classification pipeline.
    model = Pipeline(
        steps=[
            (
                "tfidf",
                TfidfVectorizer(
                    stop_words="english",
                    lowercase=True,
                ),
            ),
            (
                "classifier",
                LogisticRegression(
                    max_iter=1000,
                    random_state=42,
                ),
            ),
        ]
    )

    # Train the model.
    model.fit(X_train, y_train)

    # Evaluate the model.
    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    weighted_f1 = f1_score(y_test, y_pred, average="weighted")

    print("Model training complete.")
    print(f"Accuracy: {accuracy:.2f}")
    print(f"Weighted F1 Score: {weighted_f1:.2f}")
    print()
    print("Classification Report:")
    print(classification_report(y_test, y_pred, zero_division=0))

    # Make sure the models folder exists.
    os.makedirs("models", exist_ok=True)

    # Save the trained model pipeline.
    joblib.dump(model, MODEL_PATH)
    print(f"Model saved to: {MODEL_PATH}")

    # Create metadata describing the training run and model artifact.
    metadata = {
        "model_name": "PacerML Transaction Categorization Model",
        "model_version": "1.0.0",
        "model_type": "Logistic Regression",
        "feature_extraction": "TF-IDF",
        "dataset": data_path,
        "dataset_size": len(df),
        "training_date": datetime.now(timezone.utc).isoformat(),
        "accuracy": round(accuracy, 4),
        "weighted_f1_score": round(weighted_f1, 4),
        "categories": sorted(df["category"].unique().tolist()),
    }

    metadata_path = Path(METADATA_PATH)
    metadata_path.parent.mkdir(parents=True, exist_ok=True)

    with metadata_path.open("w", encoding="utf-8") as file:
        json.dump(metadata, file, indent=4)

    print(f"Model metadata saved to: {metadata_path}")

    return model


# This block runs only when the file is executed directly.
# Run it from the terminal with:
# python3 src/train_model.py
if __name__ == "__main__":
    train_category_model()