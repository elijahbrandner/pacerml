"""
Tests for the PacerML model metadata artifact.
"""

import json
from pathlib import Path


METADATA_PATH = Path("models/model_metadata.json")


def load_metadata() -> dict:
    """
    Load and return the saved model metadata.
    """

    assert METADATA_PATH.exists(), (
        "Model metadata file does not exist. "
        "Run python3 src/train_model.py before testing."
    )

    with METADATA_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def test_metadata_file_exists():
    assert METADATA_PATH.exists()


def test_metadata_contains_required_fields():
    metadata = load_metadata()

    required_fields = {
        "model_name",
        "model_version",
        "model_type",
        "feature_extraction",
        "dataset",
        "dataset_size",
        "training_date",
        "accuracy",
        "weighted_f1_score",
        "categories",
    }

    assert required_fields.issubset(metadata.keys())


def test_metadata_model_information():
    metadata = load_metadata()

    assert metadata["model_name"] == (
        "PacerML Transaction Categorization Model"
    )
    assert metadata["model_version"] == "1.0.0"
    assert metadata["model_type"] == "Logistic Regression"
    assert metadata["feature_extraction"] == "TF-IDF"


def test_metadata_dataset_size():
    metadata = load_metadata()

    assert metadata["dataset_size"] >= 200


def test_metadata_performance_thresholds():
    metadata = load_metadata()

    assert metadata["accuracy"] >= 0.80
    assert metadata["weighted_f1_score"] >= 0.80


def test_metadata_categories():
    metadata = load_metadata()

    expected_categories = {
        "food",
        "transportation",
        "subscriptions",
        "shopping",
        "utilities",
        "entertainment",
        "housing",
        "healthcare",
        "income",
        "savings",
    }

    assert set(metadata["categories"]) == expected_categories