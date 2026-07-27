ChatGPT
















Yesterday 11:31 AM

Pasted text(1).txt
Document
were doing a context swap from the last chat:

do you understand whats going on in the project?


Yes — I understand the project and where we left off.

You’re building PacerML for SWE-452 as the sole developer. It is a practical MLOps budgeting prototype that:

Categorizes transactions using TF-IDF + Logistic Regression

Calculates Low, Medium, or High budget risk with rule-based logic

Produces a 0–100 financial health score and A–F grade

Serves these features through a FastAPI API

Uses pytest and GitHub Actions for automated validation

Sprint 3 completed the local ML pipeline. Sprint 4 added the FastAPI endpoints, Swagger testing, API tests, CI workflow, and README updates. The current model has 0.83 accuracy and 0.83 weighted F1, the local suite has 10 passing tests, and GitHub Actions has passed. 


The project is intentionally staying limited in scope: no real banking integration, authentication, polished dashboard, production AWS system, or advanced monitoring. Swagger currently acts as the demo interface.

The immediate task from the previous chat is to merge the Sprint4 branch into main, then confirm the files are present on main and that GitHub Actions passes again. After that, we finalize the Sprint 4 submission and move into Sprint 5, likely adding lightweight AWS S3 integration, logging/model metadata, and final project polish.


now we are going to begin sprint 5:

Assessment Traits
Group
Assessment Description
This assignment serves as the culmination of your project development efforts and focuses on documenting and delivering your completed MLOps solution. Unlike the final presentation assignment, this submission emphasizes the technical implementation, supporting documentation, and demonstration of a working system. Your team will submit a comprehensive project report, complete project codebase, and a demonstration video that collectively showcase your design decisions, development process, testing, deployment strategy, and project outcomes.

Assignment Deliverables
Submit the following:

Final Project Report documenting the project's business case, requirements, design decisions, implementation, testing, deployment strategy, ethical considerations, and outcomes.

Complete Code Project submitted as either a GitHub repository link or a ZIP archive containing all source code, configuration files, documentation, and supporting artifacts necessary to build and evaluate the solution.

Project Demo Video demonstrating the system in operation, highlighting key features, functionality, workflows, and user benefits.

These deliverables should collectively demonstrate your team's ability to design, implement, evaluate, and communicate a real-world AI/ML solution using MLOps principles and practices.



Rubric Criteria

Project Tasks
62.5 points
Criteria Description
Project Tasks

5. Target
62.5 points
The project tasks identified for this sprint have been comprehensively and accurately completed without any major or minor issues.

4. Acceptable
53.13 points
The project tasks identified for this sprint have been completed, but 1–2 elements are lacking and/or minor issues need to be resolved.

3. Approaching
46.88 points
The project tasks identified for this sprint have been attempted, but 3–4 elements are lacking and/or numerous minor issues need to be resolved.

2. Insufficient
40.63 points
The project tasks identified for this sprint have been attempted, but 5–6 elements are lacking and/or major issues need to be resolved.

1. Unsatisfactory
0 points
The team does not adequately address the criteria and/or it is missing.


Project Documentation
50 points
Criteria Description
Project Documentation

5. Target
50 points
The team fully updates the Jira board, Confluence pages, and GitHub to comprehensively address all the elements below without any major or minor issues: I. The nature and scope of the tasks for this sprint. II. Specific, highly detailed tasks each team member completed. III. Challenges or issues that were addressed. IV. Specific responsibilities to be assigned. V. Completed, accurate project documents. VI. Completed coding. VII. Current and future project deadlines.

4. Acceptable
42.5 points
1–2 elements below are lacking or incomplete: I. The nature and scope of the tasks for this sprint. II. Specific, highly detailed tasks each team member completed. III. Challenges or issues that were addressed. IV. Specific responsibilities to be assigned. V. Completed, accurate project documents. VI. Completed coding. VII. Current and future project deadlines.

3. Approaching
37.5 points
3–4 elements below are lacking or incomplete: I. The nature and scope of the tasks for this sprint. II. Specific, highly detailed tasks each team member completed. III. Challenges or issues that were addressed. IV. Specific responsibilities to be assigned. V. Completed, accurate project documents. VI. Completed coding. VII. Current and future project deadlines.

2. Insufficient
32.5 points
5–6 elements below are lacking or incomplete: I. The nature and scope of the tasks for this sprint. II. Specific, highly detailed tasks each team member completed. III. Challenges or issues that were addressed. IV. Specific responsibilities to be assigned. V. Completed, accurate project documents. VI. Completed coding. VII. Current and future project deadlines.

1. Unsatisfactory
0 points
The team does not adequately address the criteria and/or it is missing.


Industry-Standard Terminology and Technical Writing
12.5 points
Criteria Description
Industry-Standard Terminology and Technical Writing

5. Target
12.5 points
Industry-standard terminology and technical writing is correct and utilized throughout.

4. Acceptable
10.63 points
Industry-standard terminology and technical writing is utilized correctly.

3. Approaching
9.38 points
Industry-standard terminology and technical writing is partially used.

2. Insufficient
8.13 points
Industry-standard terminology and technical writing is not correctly used.

1. Unsatisfactory
0 points
The team does not use industry-standard terminology and technical writing.

Total
125 points
© 2026. Grand Canyon University. All Rights Reserved.

Sprint 5 is the final implementation and submission sprint. The goal is no longer to add a large number of new features. It is to finish the strongest practical version of PacerML, clean the repository, document what was actually built, test everything, and prepare the final report and demo video.

Recommended Sprint 5 Scope
For PacerML, Sprint 5 should focus on five areas:

1. Final Code Improvements
We should add only improvements that strengthen the MLOps portion without creating unnecessary scope.

Recommended additions:

Basic application logging

Model metadata and version information

API response-time testing

Improved API input validation

Final automated tests

Optional lightweight AWS S3 artifact storage

I would treat AWS S3 as optional unless the instructor clearly requires an active cloud deployment. The assignment asks for a deployment strategy, which means we can document how the system would be deployed even if the final prototype runs locally.

2. Repository Cleanup
The GitHub repository should contain everything needed to evaluate the project:

pacerml/
├── app/
│   └── main.py
├── data/
│   └── sample_transactions.csv
├── models/
│   ├── category_model.pkl
│   └── model_metadata.json
├── src/
│   ├── budget_risk.py
│   ├── demo.py
│   ├── generate_dataset.py
│   ├── health_score.py
│   ├── predict.py
│   ├── preprocess.py
│   └── train_model.py
├── tests/
│   ├── test_api.py
│   └── test_outputs.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
The README should include:

Project overview

Features

Architecture summary

Installation instructions

Training commands

API startup command

Testing command

API endpoint examples

Model performance

CI workflow description

Limitations

Future deployment strategy

Demo video link

3. Final Project Report
The final report should be different from the Sprint 3 and Sprint 4 prototype documents. It should tell the full project story from proposal through completed solution.

Recommended Final Report Sections
Cover Page

Table of Contents

Executive Summary

Business Case and Problem Statement

Project Objectives

Scope and Stakeholders

Functional and Non-Functional Requirements

System Design and Architecture

Data Collection and Preprocessing

Machine Learning Model Development

Budget Risk and Financial Health Logic

API Implementation

MLOps Pipeline and CI/CD

Testing and Validation

Deployment Strategy

Ethical and Privacy Considerations

Challenges and Design Decisions

Project Outcomes

Limitations and Future Improvements

Sprint 5 Project Documentation

Conclusion

References

Appendices

The report should clearly distinguish between:

What was originally planned

What was actually implemented

What was intentionally deferred

Why those decisions were made

4. Final Testing
Before submission, we should confirm:

Area	Final Requirement
Dataset	250 synthetic transactions
Categorization model	At least 0.80 accuracy and weighted F1
Current model result	0.83 accuracy and 0.83 weighted F1
API endpoints	All four working
Local tests	All passing
GitHub Actions	Passing on main
Input validation	Invalid inputs return clear errors
Model artifact	Saved and loadable
Metadata	Model version and metrics documented
Demo workflow	Runs without manual fixes
README	Complete and current
5. Demo Video
The final video should demonstrate the completed system rather than only walking through code.

Recommended flow:

Briefly explain the budgeting problem

Show the GitHub repository structure

Generate or display the synthetic dataset

Train the model

Show the accuracy and weighted F1 results

Start the FastAPI server

Open Swagger documentation

Demonstrate /health

Demonstrate /categorize

Demonstrate /budget-risk

Demonstrate /financial-health

Run pytest

Show the successful GitHub Actions workflow

Explain limitations and future deployment plans

Sprint 5 Tasks for the Rubric
Because you are the sole team member, the documentation should explicitly state that all responsibilities belong to you.

Task	Responsibility	Status
Review and stabilize existing code	Elijah Brandner	Planned
Add logging and model metadata	Elijah Brandner	Planned
Improve API validation	Elijah Brandner	Planned
Expand automated tests	Elijah Brandner	Planned
Verify GitHub Actions on main	Elijah Brandner	Planned
Complete repository documentation	Elijah Brandner	Planned
Write final project report	Elijah Brandner	Planned
Record final demonstration video	Elijah Brandner	Planned
Perform final submission review	Elijah Brandner	Planned
Challenges We Should Document
The report should mention the real challenges already addressed:

The original 50-row dataset produced weak model performance

Expanding the dataset to 250 rows improved accuracy and F1 to 0.83

Budget risk prediction was simplified from a separate ML model to explainable rule-based logic

Real financial data was avoided because of privacy concerns

Full AWS deployment and dashboard development were deferred to prevent scope creep

GitHub Actions required troubleshooting before successfully passing

The project was completed individually despite team-oriented assignment language

Best Starting Point
The first Sprint 5 coding task should be:

Add model metadata and basic structured logging, then expand the tests to verify both.

This is useful, manageable, and directly supports the final report’s MLOps, monitoring, maintainability, testing, and deployment sections.


okay, lets begin then

Let’s start Sprint 5 by creating a new branch and adding model metadata first.

Run these commands from the pacerml project folder:

git checkout main
git pull origin main
git checkout -b Sprint5
git status
Then open src/train_model.py. We are going to update it so every training run saves both:

models/category_model.pkl
models/model_metadata.json
Add these imports near the top:

import json
from datetime import datetime, timezone
from pathlib import Path
After the model is trained, evaluated, and saved, add:

metadata = {
    "model_name": "PacerML Transaction Categorization Model",
    "model_version": "1.0.0",
    "model_type": "Logistic Regression",
    "feature_extraction": "TF-IDF",
    "dataset": "data/sample_transactions.csv",
    "dataset_size": len(data),
    "training_date": datetime.now(timezone.utc).isoformat(),
    "accuracy": round(accuracy, 4),
    "weighted_f1_score": round(weighted_f1, 4),
    "categories": sorted(data["category"].unique().tolist()),
}

metadata_path = Path("models/model_metadata.json")
metadata_path.parent.mkdir(parents=True, exist_ok=True)

with metadata_path.open("w", encoding="utf-8") as file:
    json.dump(metadata, file, indent=4)

print(f"Model metadata saved to {metadata_path}")
The variable names in your current file may be slightly different. The important values are:

Your full cleaned DataFrame

The calculated accuracy

The calculated weighted F1 score

The category column

Then run:

python3 src/generate_dataset.py
python3 src/train_model.py
After it finishes, confirm this file appears:

models/model_metadata.json
It should look similar to:

{
    "model_name": "PacerML Transaction Categorization Model",
    "model_version": "1.0.0",
    "model_type": "Logistic Regression",
    "feature_extraction": "TF-IDF",
    "dataset": "data/sample_transactions.csv",
    "dataset_size": 250,
    "training_date": "2026-07-25T00:00:00+00:00",
    "accuracy": 0.83,
    "weighted_f1_score": 0.83,
    "categories": [
        "entertainment",
        "food",
        "healthcare",
        "housing",
        "income",
        "savings",
        "shopping",
        "subscriptions",
        "transportation",
        "utilities"
    ]
}
Send me your current train_model.py before changing it, and I’ll place the metadata code into the exact correct location without guessing your variable names.


should this be what the file looks like:

"""
train_model.py

This file trains the first machine learning model for PacerML.

For Sprint 3, the goal is to build a baseline transaction categorization model.
The model uses transaction descriptions to predict spending categories such as
food, transportation, shopping, utilities, entertainment, subscriptions, income,
healthcare, housing, and savings.

This is intentionally simple and practical for the prototype. Later versions of
the project could include more features such as transaction amount, date, user
history, and budget behavior.
"""

import json
from datetime import datetime, timezone
from pathlib import Path

import os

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


def train_category_model(data_path: str = DATA_PATH) -> Pipeline:
    """
    Train a transaction categorization model.

    Parameters:
        data_path (str): Path to the transaction CSV file.

    Returns:
        Pipeline: A trained scikit-learn pipeline.

    Model approach:
        1. TF-IDF converts transaction descriptions into numeric features.
        2. Logistic Regression learns patterns between descriptions and categories.

    Why this matters:
        Machine learning models cannot directly understand text. TF-IDF converts
        words into numbers, and Logistic Regression uses those numbers to predict
        the most likely spending category.
    """

    # Load and clean the transaction dataset using our preprocessing pipeline.
    df = preprocess_transactions(data_path)

    # X is the input feature.
    # For the baseline model, we are only using the transaction description.
    X = df["description"]

    # y is the target label the model is trying to predict.
    # In this case, it is the known transaction category.
    y = df["category"]

    # Split the dataset into training and testing sets.
    # The training set teaches the model, while the test set checks how well it
    # performs on data it has not seen before.
    #
    # stratify=y helps keep category distribution similar in both splits.
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y,
    )

    # Create a machine learning pipeline.
    # A pipeline keeps the text vectorizer and model together so they can be
    # trained, saved, and loaded as one object.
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

    # Train the model using the training data.
    model.fit(X_train, y_train)

    # Generate predictions on the test data.
    y_pred = model.predict(X_test)

    # Evaluate the model using accuracy and weighted F1 score.
    accuracy = accuracy_score(y_test, y_pred)
    weighted_f1 = f1_score(y_test, y_pred, average="weighted")

    # Print results so they can be shown in the demo and documented later.
    print("Model training complete.")
    print(f"Accuracy: {accuracy:.2f}")
    print(f"Weighted F1 Score: {weighted_f1:.2f}")
    print()
    print("Classification Report:")
    print(classification_report(y_test, y_pred, zero_division=0))

    # Make sure the models folder exists.
    os.makedirs("models", exist_ok=True)

    # Save the trained pipeline to disk.
    # This creates a reusable model artifact for prediction.
    joblib.dump(model, MODEL_PATH)

    print(f"Model saved to: {MODEL_PATH}")

    return model

metadata = {
    "model_name": "PacerML Transaction Categorization Model",
    "model_version": "1.0.0",
    "model_type": "Logistic Regression",
    "feature_extraction": "TF-IDF",
    "dataset": "data/sample_transactions.csv",
    "dataset_size": len(data),
    "training_date": datetime.now(timezone.utc).isoformat(),
    "accuracy": round(accuracy, 4),
    "weighted_f1_score": round(weighted_f1, 4),
    "categories": sorted(data["category"].unique().tolist()),
}

metadata_path = Path("models/model_metadata.json")
metadata_path.parent.mkdir(parents=True, exist_ok=True)

with metadata_path.open("w", encoding="utf-8") as file:
    json.dump(metadata, file, indent=4)

print(f"Model metadata saved to {metadata_path}")

# This block runs only when the file is executed directly.
# Run it from the terminal with:
# python src/train_model.py
if __name__ == "__main__":
    train_category_model()

Almost, but the metadata block is currently in the wrong place.

Right now it is outside train_category_model(), so accuracy, weighted_f1, and the dataset do not exist in that scope. Also, your DataFrame variable is named df, not data.

Move the metadata code inside the function, after saving the model and before return model.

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
Then run:

python3 src/generate_dataset.py
python3 src/train_model.py
You should see both files afterward:

models/category_model.pkl
models/model_metadata.json

ok thats done

Great. Next, let’s add basic structured logging to the FastAPI app.

Open app/main.py and add this near the top with your imports:

import logging
import time
Then add this below the imports:

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger("pacerml-api")
Next, add this middleware after the FastAPI app is created:

@app.middleware("http")
async def log_requests(request, call_next):
    start_time = time.perf_counter()

    response = await call_next(request)

    duration_ms = (time.perf_counter() - start_time) * 1000

    logger.info(
        "%s %s | status=%s | duration_ms=%.2f",
        request.method,
        request.url.path,
        response.status_code,
        duration_ms,
    )

    return response
This will log:

Request method

Endpoint path

Status code

Response time in milliseconds

Run the API:

uvicorn app.main:app --reload
Then test an endpoint through Swagger at:

http://127.0.0.1:8000/docs
Your terminal should print something similar to:

2026-07-25 12:30:00 | INFO | pacerml-api | POST /categorize | status=200 | duration_ms=4.82
After confirming it works, run:

python3 -m pytest
The existing 10 tests should still pass.


here is my main.py right now, add it for me:

"""
main.py

FastAPI backend for the PacerML Sprint 4 prototype.

This API exposes the core PacerML functionality through simple local endpoints:
- Health check
- Transaction category prediction
- Budget risk scoring
- Financial health scoring

This turns the Sprint 3 command-line prototype into a basic ML service.
"""
import logging
import time

import sys
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel

# Allows this file to import modules from the src folder.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
sys.path.append(str(SRC_PATH))

from predict import predict_category
from budget_risk import summarize_budget_risk
from health_score import summarize_financial_health


app = FastAPI(
    title="PacerML API",
    description="Local API service for transaction categorization, budget risk scoring, and financial health grading.",
    version="1.0.0",
)


class CategoryRequest(BaseModel):
    """
    Request body for transaction category prediction.
    """

    description: str


class BudgetRiskRequest(BaseModel):
    """
    Request body for budget risk scoring.
    """

    total_expenses: float
    monthly_budget: float
    current_day: int
    days_in_month: int = 30


class FinancialHealthRequest(BaseModel):
    """
    Request body for financial health scoring.
    """

    total_expenses: float
    monthly_budget: float
    total_income: float
    total_savings: float
    current_day: int
    days_in_month: int = 30


@app.get("/health")
def health_check() -> dict:
    """
    Basic API health check.

    Returns:
        dict: API status message.
    """

    return {
        "status": "ok",
        "message": "PacerML API is running.",
    }


@app.post("/categorize")
def categorize_transaction(request: CategoryRequest) -> dict:
    """
    Predict the category of a transaction description.

    Example input:
        {
            "description": "Starbucks Latte"
        }
    """

    predicted_category = predict_category(request.description)

    return {
        "description": request.description,
        "predicted_category": predicted_category,
    }


@app.post("/budget-risk")
def get_budget_risk(request: BudgetRiskRequest) -> dict:
    """
    Calculate budget risk based on current spending pace.

    Example input:
        {
            "total_expenses": 1600,
            "monthly_budget": 2500,
            "current_day": 15
        }
    """

    summary = summarize_budget_risk(
        total_expenses=request.total_expenses,
        monthly_budget=request.monthly_budget,
        current_day=request.current_day,
        days_in_month=request.days_in_month,
    )

    return summary


@app.post("/financial-health")
def get_financial_health(request: FinancialHealthRequest) -> dict:
    """
    Calculate financial health score and grade.

    Example input:
        {
            "total_expenses": 1600,
            "monthly_budget": 2500,
            "total_income": 3000,
            "total_savings": 200,
            "current_day": 15
        }
    """

    summary = summarize_financial_health(
        total_expenses=request.total_expenses,
        monthly_budget=request.monthly_budget,
        total_income=request.total_income,
        total_savings=request.total_savings,
        current_day=request.current_day,
        days_in_month=request.days_in_month,
    )

    return summary

Screenshot 2026-07-25 at 12.13.13 PM.png
the endpoints are good but the pre test data they have when i press execute is causing errors

Perfect. That means the first Sprint 5 improvements are working:

model metadata is being generated

API request logging is working

Swagger examples now use valid data

invalid inputs are handled through Pydantic validation

the full pytest suite still passes

Commit this progress now:

git status
git add .
git commit -m "Add model metadata logging and API validation"
git push -u origin Sprint5
The next logical Sprint 5 task is to add tests for the new validation rules and confirm the metadata file contains the required fields. This will give us stronger evidence for the final report and rubric.


ok lets do it

Let’s add two things:

API validation tests

Model metadata tests

1. Update tests/test_api.py
Add these imports if they are not already there:

from fastapi.testclient import TestClient

from app.main import app
Make sure you have:

client = TestClient(app)
Then add these tests at the bottom of the file:

def test_categorize_rejects_empty_description():
    response = client.post(
        "/categorize",
        json={"description": ""},
    )

    assert response.status_code == 422


def test_budget_risk_rejects_zero_budget():
    response = client.post(
        "/budget-risk",
        json={
            "total_expenses": 500,
            "monthly_budget": 0,
            "current_day": 10,
            "days_in_month": 30,
        },
    )

    assert response.status_code == 422


def test_budget_risk_rejects_invalid_current_day():
    response = client.post(
        "/budget-risk",
        json={
            "total_expenses": 500,
            "monthly_budget": 2000,
            "current_day": 0,
            "days_in_month": 30,
        },
    )

    assert response.status_code == 422


def test_budget_risk_rejects_invalid_days_in_month():
    response = client.post(
        "/budget-risk",
        json={
            "total_expenses": 500,
            "monthly_budget": 2000,
            "current_day": 10,
            "days_in_month": 40,
        },
    )

    assert response.status_code == 422


def test_financial_health_rejects_negative_income():
    response = client.post(
        "/financial-health",
        json={
            "total_expenses": 1000,
            "monthly_budget": 2500,
            "total_income": -500,
            "total_savings": 200,
            "current_day": 15,
            "days_in_month": 30,
        },
    )

    assert response.status_code == 422


def test_financial_health_rejects_negative_savings():
    response = client.post(
        "/financial-health",
        json={
            "total_expenses": 1000,
            "monthly_budget": 2500,
            "total_income": 3000,
            "total_savings": -100,
            "current_day": 15,
            "days_in_month": 30,
        },
    )

    assert response.status_code == 422
2. Create tests/test_metadata.py
Create a new file:

tests/test_metadata.py
Paste this into it:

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
3. Run Everything
Run training first so the metadata file is current:

python3 src/train_model.py
Then run:

python3 -m pytest
You should now have more than the previous 10 tests. Based on these additions, you will likely see around:

22 passed
The exact count depends on how many tests are already in test_api.py.

Once they pass, commit:

git add .
git commit -m "Add API validation and model metadata tests"
git push

Today 3:36 PM
this is my test_api.py, fill it in for me:

"""
test_api.py

API tests for the PacerML Sprint 4 prototype.

These tests validate that the FastAPI endpoints return successful responses
and include the expected output fields.
"""

import sys
from pathlib import Path

from fastapi.testclient import TestClient

# Allow tests to import the FastAPI app from the app folder.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
APP_PATH = PROJECT_ROOT / "app"
SRC_PATH = PROJECT_ROOT / "src"

sys.path.append(str(APP_PATH))
sys.path.append(str(SRC_PATH))

from main import app


client = TestClient(app)


def test_health_endpoint():
    """
    Test that the health endpoint returns a successful API status.
    """

    response = client.get("/health")

    assert response.status_code == 200
    data = response.json()

    assert data["status"] == "ok"
    assert "message" in data


def test_categorize_endpoint():
    """
    Test that the categorize endpoint returns a predicted category.
    """

    response = client.post(
        "/categorize",
        json={
            "description": "Starbucks Latte"
        },
    )

    assert response.status_code == 200
    data = response.json()

    assert data["description"] == "Starbucks Latte"
    assert "predicted_category" in data
    assert isinstance(data["predicted_category"], str)


def test_budget_risk_endpoint():
    """
    Test that the budget risk endpoint returns a valid risk level.
    """

    response = client.post(
        "/budget-risk",
        json={
            "total_expenses": 1600,
            "monthly_budget": 2500,
            "current_day": 15,
            "days_in_month": 30,
        },
    )

    assert response.status_code == 200
    data = response.json()

    assert "risk_level" in data
    assert data["risk_level"] in ["Low", "Medium", "High"]
    assert "actual_usage_percent" in data
    assert "expected_usage_percent" in data


def test_financial_health_endpoint():
    """
    Test that the financial health endpoint returns score, grade, and risk.
    """

    response = client.post(
        "/financial-health",
        json={
            "total_expenses": 1600,
            "monthly_budget": 2500,
            "total_income": 3000,
            "total_savings": 200,
            "current_day": 15,
            "days_in_month": 30,
        },
    )

    assert response.status_code == 200
    data = response.json()

    assert "financial_health_score" in data
    assert "financial_health_grade" in data
    assert "budget_risk" in data

    assert 0 <= data["financial_health_score"] <= 100
    assert data["financial_health_grade"] in ["A", "B", "C", "D", "F"]
    assert data["budget_risk"] in ["Low", "Medium", "High"]

Replace your current test_api.py with this:

"""
test_api.py

API tests for the PacerML prototype.

These tests validate that the FastAPI endpoints return successful responses,
include the expected output fields, and reject invalid request data.
"""

import sys
from pathlib import Path

from fastapi.testclient import TestClient

# Allow tests to import the FastAPI app from the app folder.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
APP_PATH = PROJECT_ROOT / "app"
SRC_PATH = PROJECT_ROOT / "src"

sys.path.append(str(APP_PATH))
sys.path.append(str(SRC_PATH))

from main import app


client = TestClient(app)


def test_health_endpoint():
    """
    Test that the health endpoint returns a successful API status.
    """

    response = client.get("/health")

    assert response.status_code == 200
    data = response.json()

    assert data["status"] == "ok"
    assert "message" in data


def test_categorize_endpoint():
    """
    Test that the categorize endpoint returns a predicted category.
    """

    response = client.post(
        "/categorize",
        json={
            "description": "Starbucks Latte",
        },
    )

    assert response.status_code == 200
    data = response.json()

    assert data["description"] == "Starbucks Latte"
    assert "predicted_category" in data
    assert isinstance(data["predicted_category"], str)


def test_budget_risk_endpoint():
    """
    Test that the budget risk endpoint returns a valid risk level.
    """

    response = client.post(
        "/budget-risk",
        json={
            "total_expenses": 1600,
            "monthly_budget": 2500,
            "current_day": 15,
            "days_in_month": 30,
        },
    )

    assert response.status_code == 200
    data = response.json()

    assert "risk_level" in data
    assert data["risk_level"] in ["Low", "Medium", "High"]
    assert "actual_usage_percent" in data
    assert "expected_usage_percent" in data


def test_financial_health_endpoint():
    """
    Test that the financial health endpoint returns score, grade, and risk.
    """

    response = client.post(
        "/financial-health",
        json={
            "total_expenses": 1600,
            "monthly_budget": 2500,
            "total_income": 3000,
            "total_savings": 200,
            "current_day": 15,
            "days_in_month": 30,
        },
    )

    assert response.status_code == 200
    data = response.json()

    assert "financial_health_score" in data
    assert "financial_health_grade" in data
    assert "budget_risk" in data

    assert 0 <= data["financial_health_score"] <= 100
    assert data["financial_health_grade"] in ["A", "B", "C", "D", "F"]
    assert data["budget_risk"] in ["Low", "Medium", "High"]


def test_categorize_rejects_empty_description():
    """
    Test that an empty transaction description is rejected.
    """

    response = client.post(
        "/categorize",
        json={
            "description": "",
        },
    )

    assert response.status_code == 422


def test_budget_risk_rejects_zero_budget():
    """
    Test that a zero monthly budget is rejected.
    """

    response = client.post(
        "/budget-risk",
        json={
            "total_expenses": 500,
            "monthly_budget": 0,
            "current_day": 10,
            "days_in_month": 30,
        },
    )

    assert response.status_code == 422


def test_budget_risk_rejects_negative_expenses():
    """
    Test that negative expenses are rejected.
    """

    response = client.post(
        "/budget-risk",
        json={
            "total_expenses": -500,
            "monthly_budget": 2000,
            "current_day": 10,
            "days_in_month": 30,
        },
    )

    assert response.status_code == 422


def test_budget_risk_rejects_invalid_current_day():
    """
    Test that a current day below 1 is rejected.
    """

    response = client.post(
        "/budget-risk",
        json={
            "total_expenses": 500,
            "monthly_budget": 2000,
            "current_day": 0,
            "days_in_month": 30,
        },
    )

    assert response.status_code == 422


def test_budget_risk_rejects_invalid_days_in_month():
    """
    Test that an invalid number of days in the month is rejected.
    """

    response = client.post(
        "/budget-risk",
        json={
            "total_expenses": 500,
            "monthly_budget": 2000,
            "current_day": 10,
            "days_in_month": 40,
        },
    )

    assert response.status_code == 422


def test_financial_health_rejects_zero_budget():
    """
    Test that the financial health endpoint rejects a zero budget.
    """

    response = client.post(
        "/financial-health",
        json={
            "total_expenses": 1000,
            "monthly_budget": 0,
            "total_income": 3000,
            "total_savings": 200,
            "current_day": 15,
            "days_in_month": 30,
        },
    )

    assert response.status_code == 422


def test_financial_health_rejects_negative_income():
    """
    Test that negative income is rejected.
    """

    response = client.post(
        "/financial-health",
        json={
            "total_expenses": 1000,
            "monthly_budget": 2500,
            "total_income": -500,
            "total_savings": 200,
            "current_day": 15,
            "days_in_month": 30,
        },
    )

    assert response.status_code == 422


def test_financial_health_rejects_negative_savings():
    """
    Test that negative savings are rejected.
    """

    response = client.post(
        "/financial-health",
        json={
            "total_expenses": 1000,
            "monthly_budget": 2500,
            "total_income": 3000,
            "total_savings": -100,
            "current_day": 15,
            "days_in_month": 30,
        },
    )

    assert response.status_code == 422


def test_financial_health_rejects_invalid_current_day():
    """
    Test that the financial health endpoint rejects an invalid current day.
    """

    response = client.post(
        "/financial-health",
        json={
            "total_expenses": 1000,
            "monthly_budget": 2500,
            "total_income": 3000,
            "total_savings": 200,
            "current_day": 32,
            "days_in_month": 30,
        },
    )

    assert response.status_code == 422
Then run:

python3 -m pytest
You should have nine additional API validation tests beyond the original four in this file.


Screenshot 2026-07-26 at 3.38.22 PM.png

Nice — everything passed.

You now have:

25 passing tests

Model accuracy: 0.83

Weighted F1 score: 0.83

Model artifact saved successfully

Model metadata saved successfully

API validation tests passing

Metadata tests passing

Existing output tests still passing

The five warnings are deprecation warnings from dependencies like Starlette, HTTPX, Joblib, and NumPy. They are not test failures and do not need to be fixed for this project.

Commit and push this checkpoint:

git add .
git commit -m "Add model metadata and API validation tests"
git push
After that, the next Sprint 5 task should be updating the README so it accurately documents the final model metadata, logging, validation, testing, and current results.


ok here is the readme:

# PacerML

PacerML is a local MLOps budgeting prototype that uses transaction data to generate financial insights. The project focuses on transaction categorization, budget risk scoring, and financial health grading.

This project was created for SWE-452 as a practical proof of concept. The goal is not to build a full banking application or polished financial dashboard. Instead, PacerML demonstrates the core machine learning workflow behind a budgeting-focused MLOps system.

## Project Overview

PacerML takes sample transaction data, cleans and preprocesses it, trains a baseline machine learning model, predicts transaction categories, calculates budget risk, and assigns a financial health score and letter grade.

The current Sprint prototype includes:

- Synthetic transaction dataset generation
- Transaction data preprocessing
- Baseline transaction categorization model
- Model evaluation using accuracy and weighted F1 score
- Saved model artifact
- Category prediction script
- Rule-based budget risk scoring
- Financial health score and A-F grade logic
- Full prototype demo script
- Basic validation tests

## Current Scope

The Sprint 3 prototype focuses on the core ML workflow. The following features are intentionally outside the current scope:

- Full user authentication
- Real bank account integration
- Real personal financial data
- Fully deployed production cloud infrastructure
- Polished dashboard UI
- Advanced model retraining automation
- Full-scale monitoring and alerting
- Complete CI/CD deployment to AWS

These features may be considered future enhancements, but the current goal is to keep the prototype practical and focused.

## Project Structure

text
pacerml/
├── data/
│   └── sample_transactions.csv
├── models/
│   └── category_model.pkl
├── src/
│   ├── budget_risk.py
│   ├── demo.py
│   ├── generate_dataset.py
│   ├── health_score.py
│   ├── predict.py
│   ├── preprocess.py
│   └── train_model.py
├── tests/
│   └── test_outputs.py
├── requirements.txt
├── README.md
└── .gitignore


## Technology Stack

- Python
- pandas
- NumPy
- scikit-learn
- joblib
- pytest
- GitHub

## Setup Instructions

Clone the repository:

bash
git clone https://github.com/YOUR_USERNAME/pacerml.git
cd pacerml


Install dependencies:

bash
python3 -m pip install -r requirements.txt


If using a virtual environment:

bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt


## Generate the Synthetic Dataset

The project uses synthetic data instead of real financial data.

Run:

bash
python3 src/generate_dataset.py


This creates a balanced transaction dataset with categories such as:

- food
- transportation
- subscriptions
- shopping
- utilities
- entertainment
- housing
- healthcare
- income
- savings

## Preprocess the Data

Run:

bash
python3 src/preprocess.py


The preprocessing pipeline validates the required columns, removes duplicates, handles missing values, standardizes text fields, converts dates, and prepares transaction records for model training.

## Train the Model

Run:

bash
python3 src/train_model.py


The model uses TF-IDF vectorization and Logistic Regression to classify transaction descriptions into spending categories.

Current model performance:

text
Accuracy: 0.83
Weighted F1 Score: 0.83


The trained model is saved locally to:

text
models/category_model.pkl


## Run Category Predictions

Run:

bash
python3 src/predict.py


This loads the saved model and predicts categories for sample transaction descriptions.

Example output:

text
Starbucks Latte -> food
Chevron Fuel Station -> transportation
Amazon Online Order -> shopping
Electric Utility Payment -> utilities
Monthly Rent -> housing
Payroll Deposit -> income


## Run Budget Risk Scoring

Run:

bash
python3 src/budget_risk.py


The budget risk logic classifies spending behavior as:

- Low
- Medium
- High

The risk score compares actual budget usage against expected usage based on the current day of the month.

## Run Financial Health Scoring

Run:

bash
python3 src/health_score.py


The financial health scoring system produces:

- Financial health score from 0 to 100
- Letter grade from A to F
- Budget risk level

Grade scale:

text
A: 90-100
B: 80-89
C: 70-79
D: 60-69
F: Below 60


## Run the Full Prototype Demo

Run:

bash
python3 src/demo.py


The demo script shows the full Sprint 3 prototype workflow:

1. Transaction category predictions
2. Budget risk summary
3. Financial health summary

This is the recommended script for the Sprint 3 video walkthrough.

## Run Tests

Run:

bash
python3 -m pytest


Current test result:

text
10 passed


The tests validate:

- Budget risk output labels
- Budget risk summary fields
- Financial health score range
- Score-to-grade conversion
- Financial health summary fields
- Preprocessing output

## Sprint 3 Status

The Sprint 3 prototype successfully demonstrates the core PacerML workflow. The system can generate synthetic transaction data, preprocess the data, train a baseline ML model, evaluate model performance, predict transaction categories, calculate budget risk, assign financial health grades, and validate key outputs with automated tests.

## Sprint 4 API Prototype

Sprint 4 adds a FastAPI backend that exposes the core PacerML prototype through local API endpoints. This turns the Sprint 3 command-line prototype into a simple ML service.

### Run the API

Before running the API, make sure dependencies are installed:

bash
python3 -m pip install -r requirements.txt


Train the model so the model artifact exists:

bash
python3 src/train_model.py


Start the API server:

bash
uvicorn app.main:app --reload


Open the Swagger API documentation in a browser:

text
http://127.0.0.1:8000/docs


### API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | Confirms the API is running |
| POST | /categorize | Predicts a transaction category |
| POST | /budget-risk | Returns Low, Medium, or High budget risk |
| POST | /financial-health | Returns financial health score, grade, and risk |

### Example Category Request

json
{
  "description": "Starbucks Latte"
}


Example response:

json
{
  "description": "Starbucks Latte",
  "predicted_category": "food"
}


### Example Budget Risk Request

json
{
  "total_expenses": 1600,
  "monthly_budget": 2500,
  "current_day": 15,
  "days_in_month": 30
}


Example response includes:

json
{
  "risk_level": "Medium"
}


### Example Financial Health Request

json
{
  "total_expenses": 1600,
  "monthly_budget": 2500,
  "total_income": 3000,
  "total_savings": 200,
  "current_day": 15,
  "days_in_month": 30
}


Example response includes:

json
{
  "financial_health_score": 80,
  "financial_health_grade": "B",
  "budget_risk": "Medium"
}


## Continuous Integration

Sprint 4 also adds a GitHub Actions workflow for basic CI validation. The workflow installs project dependencies, generates the dataset, trains the model, and runs the automated test suite.

Local tests can be run with:

bash
python3 -m pytest


Current local test result:

text
10 passed



Replace the README with this updated version:

# PacerML

PacerML is a local MLOps budgeting prototype that uses transaction data to generate financial insights. The project focuses on transaction categorization, budget risk scoring, and financial health grading.

This project was created for SWE-452 as a practical proof of concept. The goal is not to build a full banking application or polished financial dashboard. Instead, PacerML demonstrates the core machine learning and MLOps workflow behind a budgeting-focused system.

## Project Overview

PacerML generates sample transaction data, cleans and preprocesses it, trains a baseline machine learning model, predicts transaction categories, calculates budget risk, and assigns a financial health score and letter grade.

The current prototype includes:

- Synthetic transaction dataset generation
- Transaction data preprocessing and validation
- Baseline transaction categorization model
- Model evaluation using accuracy and weighted F1 score
- Saved model artifact
- Model metadata and version information
- Category prediction logic
- Rule-based budget risk scoring
- Financial health score and A-F grade logic
- FastAPI backend
- Swagger API documentation
- API request logging and response-time tracking
- Pydantic input validation
- Automated tests using pytest
- GitHub Actions continuous integration
- Local command-line demo

## Current Scope

PacerML focuses on the core ML and MLOps workflow. The following features are intentionally outside the current implementation scope:

- Full user authentication
- Real bank account integration
- Real personal financial data
- Production-scale cloud infrastructure
- Polished dashboard UI
- Advanced model retraining automation
- Full-scale monitoring and alerting
- Production deployment to AWS

These features may be considered future enhancements. The current implementation remains practical, testable, explainable, and appropriate for a course-based MLOps prototype.

## Project Structure

```text
pacerml/
├── app/
│   └── main.py
├── data/
│   └── sample_transactions.csv
├── models/
│   ├── category_model.pkl
│   └── model_metadata.json
├── src/
│   ├── budget_risk.py
│   ├── demo.py
│   ├── generate_dataset.py
│   ├── health_score.py
│   ├── predict.py
│   ├── preprocess.py
│   └── train_model.py
├── tests/
│   ├── test_api.py
│   ├── test_metadata.py
│   └── test_outputs.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
Technology Stack
Python

pandas

NumPy

scikit-learn

joblib

FastAPI

Uvicorn

Pydantic

HTTPX

pytest

GitHub

GitHub Actions

Setup Instructions
Clone the repository:

git clone https://github.com/YOUR_USERNAME/pacerml.git
cd pacerml
Install dependencies:

python3 -m pip install -r requirements.txt
Optional virtual environment setup:

python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
Generate the Synthetic Dataset
PacerML uses synthetic data instead of real financial data to avoid privacy and security concerns.

Run:

python3 src/generate_dataset.py
This creates a balanced dataset containing 250 transactions across the following categories:

food

transportation

subscriptions

shopping

utilities

entertainment

housing

healthcare

income

savings

The generated dataset is saved to:

data/sample_transactions.csv
Preprocess the Data
Run:

python3 src/preprocess.py
The preprocessing pipeline:

Validates required columns

Removes duplicate records

Handles missing values

Standardizes transaction descriptions

Standardizes category and transaction type labels

Converts transaction dates

Converts numeric fields

Removes invalid budget values

Creates date-based features

Train the Model
Run:

python3 src/train_model.py
The transaction categorization model uses:

TF-IDF vectorization for text feature extraction

Logistic Regression for classification

A stratified train-test split

Accuracy and weighted F1 score for evaluation

Current model performance:

Accuracy: 0.83
Weighted F1 Score: 0.83
The trained model is saved to:

models/category_model.pkl
Model Metadata
Each training run also creates a metadata artifact:

models/model_metadata.json
The metadata file includes:

Model name

Model version

Model type

Feature extraction method

Dataset path

Dataset size

Training timestamp

Accuracy

Weighted F1 score

Supported categories

This provides basic model versioning, reproducibility, and traceability.

Run Category Predictions
Run:

python3 src/predict.py
This loads the saved model artifact and predicts categories for new transaction descriptions.

Example output:

Starbucks Latte -> food
Chevron Fuel Station -> transportation
Amazon Online Order -> shopping
Electric Utility Payment -> utilities
Monthly Rent -> housing
Payroll Deposit -> income
Run Budget Risk Scoring
Run:

python3 src/budget_risk.py
Budget risk is classified as:

Low

Medium

High

The rule-based scoring logic compares actual budget usage against expected budget usage based on the current day of the month.

This approach was selected because it is explainable, testable, and appropriate for the current prototype.

Run Financial Health Scoring
Run:

python3 src/health_score.py
The financial health scoring system returns:

Financial health score from 0 to 100

Financial health grade from A to F

Budget risk level

Grade scale:

A: 90-100
B: 80-89
C: 70-79
D: 60-69
F: Below 60
The scoring logic considers:

Total expenses

Monthly budget

Total income

Total savings

Current day of the month

Budget risk

Expense-to-income ratio

Savings rate

Run the Command-Line Demo
Run:

python3 src/demo.py
The demo script shows:

Transaction category predictions

Budget risk summary

Financial health summary

Run the API
Train the model before starting the API:

python3 src/train_model.py
Start the FastAPI server:

uvicorn app.main:app --reload
Open Swagger API documentation:

http://127.0.0.1:8000/docs
API Endpoints
Method	Endpoint	Purpose
GET	/health	Confirms the API is running
POST	/categorize	Predicts a transaction category
POST	/budget-risk	Returns Low, Medium, or High budget risk
POST	/financial-health	Returns financial health score, grade, and risk
Example Category Request
{
  "description": "Starbucks Latte"
}
Example response:

{
  "description": "Starbucks Latte",
  "predicted_category": "food"
}
Example Budget Risk Request
{
  "total_expenses": 1600,
  "monthly_budget": 2500,
  "current_day": 15,
  "days_in_month": 30
}
Example response:

{
  "total_expenses": 1600,
  "monthly_budget": 2500,
  "remaining_budget": 900,
  "actual_usage_percent": 64,
  "expected_usage_percent": 50,
  "risk_level": "Medium"
}
Example Financial Health Request
{
  "total_expenses": 1600,
  "monthly_budget": 2500,
  "total_income": 3000,
  "total_savings": 200,
  "current_day": 15,
  "days_in_month": 30
}
Example response:

{
  "total_expenses": 1600,
  "monthly_budget": 2500,
  "total_income": 3000,
  "total_savings": 200,
  "financial_health_score": 80,
  "financial_health_grade": "B",
  "budget_risk": "Medium"
}
API Validation
Pydantic request models validate incoming API data before it reaches the scoring logic.

Current validation includes:

Transaction descriptions cannot be empty

Expenses cannot be negative

Monthly budgets must be greater than zero

Income cannot be negative

Savings cannot be negative

Current day must be between 1 and 31

Days in the month must be between 28 and 31

Invalid requests return a structured HTTP 422 validation response.

Logging and Monitoring
PacerML includes basic structured API request logging.

Each API request records:

HTTP method

Endpoint path

Response status code

Response duration in milliseconds

Example:

2026-07-26 15:30:00 | INFO | pacerml-api | POST /categorize | status=200 | duration_ms=3.82
This provides lightweight observability for the local prototype. Future improvements could include MLflow, structured log files, model drift monitoring, and AWS CloudWatch.

Automated Testing
Run the complete test suite with:

python3 -m pytest
Current result:

25 passed
The tests validate:

Preprocessing output

Budget risk labels

Budget risk summary fields

Financial health score range

Score-to-grade conversion

Financial health summary fields

API health endpoint

Category prediction endpoint

Budget risk endpoint

Financial health endpoint

Invalid API request rejection

Model metadata file creation

Model metadata required fields

Model version information

Dataset size

Model performance thresholds

Supported transaction categories

Dependency deprecation warnings may appear during testing, but they do not affect the successful test result.

Continuous Integration
GitHub Actions provides automated continuous integration.

The CI workflow:

Checks out the repository

Sets up Python

Installs dependencies

Generates the synthetic dataset

Trains the transaction categorization model

Creates the model and metadata artifacts

Runs the complete pytest suite

The workflow helps ensure that the code, model pipeline, API, and automated tests continue to work after repository changes.

Current Project Results
Criteria	Target	Current Result	Status
Dataset size	200+ rows	250 rows	Met
Model accuracy	At least 0.80	0.83	Met
Weighted F1 score	At least 0.80	0.83	Met
API endpoints	4	4 implemented	Met
Automated tests	All pass	25 passed	Met
CI workflow	Successful run	Passed	Met
Model artifact	Saved and reusable	Implemented	Met
Model metadata	Versioned metadata file	Implemented	Met
Input validation	Reject invalid requests	Implemented	Met
API logging	Method, path, status, duration	Implemented	Met
Design Decisions
Synthetic Data
Synthetic transaction data was selected to avoid using real financial records, banking credentials, account numbers, or personally identifiable information.

Baseline Classification Model
TF-IDF and Logistic Regression were selected because they provide a simple, explainable, and effective baseline for transaction description classification.

Rule-Based Budget Risk
Budget risk was implemented using rule-based logic instead of a second ML model. This reduces unnecessary complexity and makes the result easier to explain and validate.

Local API Deployment
FastAPI and Swagger are used to demonstrate model serving locally without requiring a full dashboard or production cloud environment.

Automated Validation
pytest and GitHub Actions are used to verify the ML pipeline, scoring logic, API behavior, input validation, and model metadata.

Limitations
Current limitations include:

The model is trained using synthetic data

Transaction categorization relies mainly on transaction descriptions

Budget risk is rule-based rather than ML-based

The system does not support authentication

The system does not connect to real banks

The API currently runs locally

No production database is used

No polished dashboard is included

Monitoring is limited to request logs, model metrics, and test output

Deployment Strategy
The current prototype runs locally. A future deployment could use:

FastAPI for model serving

Docker for containerization

AWS S3 for datasets and model artifacts

AWS RDS PostgreSQL for transaction and prediction storage

AWS EC2 or Elastic Beanstalk for API hosting

AWS CloudWatch for logs and monitoring

MLflow for experiment and model tracking

GitHub Actions for automated testing and deployment

The local implementation demonstrates the required architecture and provides a foundation for a future cloud deployment.

Ethical and Privacy Considerations
PacerML was designed to reduce financial data privacy risks.

The project:

Uses synthetic data

Does not collect bank credentials

Does not collect account numbers

Does not collect Social Security numbers

Does not connect to real banking institutions

Avoids unnecessary personally identifiable information

Uses explainable scoring logic

Documents limitations of synthetic model performance

Predictions and financial health grades should be treated as informational guidance rather than professional financial advice.

Project Status
PacerML currently provides a working end-to-end MLOps proof of concept.

The system can:

Generate synthetic transaction data

Preprocess and validate transaction records

Train and evaluate a transaction categorization model

Save a reusable model artifact

Save model metadata

Predict transaction categories

Calculate budget risk

Generate financial health scores and grades

Serve predictions through FastAPI

Validate incoming API requests

Log API request performance

Run automated tests

Execute continuous integration through GitHub Actions

Future Improvements
Possible future improvements include:

More diverse transaction data

Realistic anonymized public datasets

Model comparison against Random Forest or Naive Bayes

Prediction confidence scores

Batch CSV upload

Simple user dashboard

Docker containerization

AWS S3 artifact storage

PostgreSQL database integration

MLflow experiment tracking

Model drift detection

Automated retraining

Production cloud deployment


Before committing, replace:

```text
https://github.com/YOUR_USERNAME/pacerml.git
with your actual repository URL.

Then commit the README update:

git add README.md
git commit -m "Update README for final PacerML implementation"
git push

README.md

Replace the placeholder GitHub URL inside it with your actual repository URL before committing. 


no just put it here dont put it in a file.

# PacerML

PacerML is a local MLOps budgeting prototype that uses transaction data to generate financial insights. The project focuses on transaction categorization, budget risk scoring, and financial health grading.

This project was created for SWE-452 as a practical proof of concept. The goal is not to build a full banking application or polished financial dashboard. Instead, PacerML demonstrates the core machine learning and MLOps workflow behind a budgeting-focused system.

## Project Overview

PacerML generates sample transaction data, cleans and preprocesses it, trains a baseline machine learning model, predicts transaction categories, calculates budget risk, and assigns a financial health score and letter grade.

The current prototype includes:

- Synthetic transaction dataset generation
- Transaction data preprocessing and validation
- Baseline transaction categorization model
- Model evaluation using accuracy and weighted F1 score
- Saved model artifact
- Model metadata and version information
- Category prediction logic
- Rule-based budget risk scoring
- Financial health score and A-F grade logic
- FastAPI backend
- Swagger API documentation
- API request logging and response-time tracking
- Pydantic input validation
- Automated tests using pytest
- GitHub Actions continuous integration
- Local command-line demo

## Current Scope

PacerML focuses on the core ML and MLOps workflow. The following features are intentionally outside the current implementation scope:

- Full user authentication
- Real bank account integration
- Real personal financial data
- Production-scale cloud infrastructure
- Polished dashboard UI
- Advanced model retraining automation
- Full-scale monitoring and alerting
- Production deployment to AWS

These features may be considered future enhancements. The current implementation remains practical, testable, explainable, and appropriate for a course-based MLOps prototype.

## Project Structure

```text
pacerml/
├── app/
│   └── main.py
├── data/
│   └── sample_transactions.csv
├── models/
│   ├── category_model.pkl
│   └── model_metadata.json
├── src/
│   ├── budget_risk.py
│   ├── demo.py
│   ├── generate_dataset.py
│   ├── health_score.py
│   ├── predict.py
│   ├── preprocess.py
│   └── train_model.py
├── tests/
│   ├── test_api.py
│   ├── test_metadata.py
│   └── test_outputs.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
Technology Stack
Python

pandas

NumPy

scikit-learn

joblib

FastAPI

Uvicorn

Pydantic

HTTPX

pytest

GitHub

GitHub Actions

Setup Instructions
Clone the repository:

git clone https://github.com/YOUR_USERNAME/pacerml.git
cd pacerml
Install dependencies:

python3 -m pip install -r requirements.txt
Optional virtual environment setup:

python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
Generate the Synthetic Dataset
PacerML uses synthetic data instead of real financial data to avoid privacy and security concerns.

Run:

python3 src/generate_dataset.py
This creates a balanced dataset containing 250 transactions across the following categories:

food

transportation

subscriptions

shopping

utilities

entertainment

housing

healthcare

income

savings

The generated dataset is saved to:

data/sample_transactions.csv
Preprocess the Data
Run:

python3 src/preprocess.py
The preprocessing pipeline:

Validates required columns

Removes duplicate records

Handles missing values

Standardizes transaction descriptions

Standardizes category and transaction type labels

Converts transaction dates

Converts numeric fields

Removes invalid budget values

Creates date-based features

Train the Model
Run:

python3 src/train_model.py
The transaction categorization model uses:

TF-IDF vectorization for text feature extraction

Logistic Regression for classification

A stratified train-test split

Accuracy and weighted F1 score for evaluation

Current model performance:

Accuracy: 0.83
Weighted F1 Score: 0.83
The trained model is saved to:

models/category_model.pkl
Model Metadata
Each training run also creates a metadata artifact:

models/model_metadata.json
The metadata file includes:

Model name

Model version

Model type

Feature extraction method

Dataset path

Dataset size

Training timestamp

Accuracy

Weighted F1 score

Supported categories

This provides basic model versioning, reproducibility, and traceability.

Run Category Predictions
Run:

python3 src/predict.py
This loads the saved model artifact and predicts categories for new transaction descriptions.

Example output:

Starbucks Latte -> food
Chevron Fuel Station -> transportation
Amazon Online Order -> shopping
Electric Utility Payment -> utilities
Monthly Rent -> housing
Payroll Deposit -> income
Run Budget Risk Scoring
Run:

python3 src/budget_risk.py
Budget risk is classified as:

Low

Medium

High

The rule-based scoring logic compares actual budget usage against expected budget usage based on the current day of the month.

This approach was selected because it is explainable, testable, and appropriate for the current prototype.

Run Financial Health Scoring
Run:

python3 src/health_score.py
The financial health scoring system returns:

Financial health score from 0 to 100

Financial health grade from A to F

Budget risk level

Grade scale:

A: 90-100
B: 80-89
C: 70-79
D: 60-69
F: Below 60
The scoring logic considers:

Total expenses

Monthly budget

Total income

Total savings

Current day of the month

Budget risk

Expense-to-income ratio

Savings rate

Run the Command-Line Demo
Run:

python3 src/demo.py
The demo script shows:

Transaction category predictions

Budget risk summary

Financial health summary

Run the API
Train the model before starting the API:

python3 src/train_model.py
Start the FastAPI server:

uvicorn app.main:app --reload
Open Swagger API documentation:

http://127.0.0.1:8000/docs
API Endpoints
Method	Endpoint	Purpose
GET	/health	Confirms the API is running
POST	/categorize	Predicts a transaction category
POST	/budget-risk	Returns Low, Medium, or High budget risk
POST	/financial-health	Returns financial health score, grade, and risk
Example Category Request
{
  "description": "Starbucks Latte"
}
Example response:

{
  "description": "Starbucks Latte",
  "predicted_category": "food"
}
Example Budget Risk Request
{
  "total_expenses": 1600,
  "monthly_budget": 2500,
  "current_day": 15,
  "days_in_month": 30
}
Example response:

{
  "total_expenses": 1600,
  "monthly_budget": 2500,
  "remaining_budget": 900,
  "actual_usage_percent": 64,
  "expected_usage_percent": 50,
  "risk_level": "Medium"
}
Example Financial Health Request
{
  "total_expenses": 1600,
  "monthly_budget": 2500,
  "total_income": 3000,
  "total_savings": 200,
  "current_day": 15,
  "days_in_month": 30
}
Example response:

{
  "total_expenses": 1600,
  "monthly_budget": 2500,
  "total_income": 3000,
  "total_savings": 200,
  "financial_health_score": 80,
  "financial_health_grade": "B",
  "budget_risk": "Medium"
}
API Validation
Pydantic request models validate incoming API data before it reaches the scoring logic.

Current validation includes:

Transaction descriptions cannot be empty

Expenses cannot be negative

Monthly budgets must be greater than zero

Income cannot be negative

Savings cannot be negative

Current day must be between 1 and 31

Days in the month must be between 28 and 31

Invalid requests return a structured HTTP 422 validation response.

Logging and Monitoring
PacerML includes basic structured API request logging.

Each API request records:

HTTP method

Endpoint path

Response status code

Response duration in milliseconds

Example:

2026-07-26 15:30:00 | INFO | pacerml-api | POST /categorize | status=200 | duration_ms=3.82
This provides lightweight observability for the local prototype. Future improvements could include MLflow, structured log files, model drift monitoring, and AWS CloudWatch.

Automated Testing
Run the complete test suite with:

python3 -m pytest
Current result:

25 passed
The tests validate:

Preprocessing output

Budget risk labels

Budget risk summary fields

Financial health score range

Score-to-grade conversion

Financial health summary fields

API health endpoint

Category prediction endpoint

Budget risk endpoint

Financial health endpoint

Invalid API request rejection

Model metadata file creation

Model metadata required fields

Model version information

Dataset size

Model performance thresholds

Supported transaction categories

Dependency deprecation warnings may appear during testing, but they do not affect the successful test result.

Continuous Integration
GitHub Actions provides automated continuous integration.

The CI workflow:

Checks out the repository

Sets up Python

Installs dependencies

Generates the synthetic dataset

Trains the transaction categorization model

Creates the model and metadata artifacts

Runs the complete pytest suite

The workflow helps ensure that the code, model pipeline, API, and automated tests continue to work after repository changes.

Current Project Results
Criteria	Target	Current Result	Status
Dataset size	200+ rows	250 rows	Met
Model accuracy	At least 0.80	0.83	Met
Weighted F1 score	At least 0.80	0.83	Met
API endpoints	4	4 implemented	Met
Automated tests	All pass	25 passed	Met
CI workflow	Successful run	Passed	Met
Model artifact	Saved and reusable	Implemented	Met
Model metadata	Versioned metadata file	Implemented	Met
Input validation	Reject invalid requests	Implemented	Met
API logging	Method, path, status, duration	Implemented	Met
Design Decisions
Synthetic Data
Synthetic transaction data was selected to avoid using real financial records, banking credentials, account numbers, or personally identifiable information.

Baseline Classification Model
TF-IDF and Logistic Regression were selected because they provide a simple, explainable, and effective baseline for transaction description classification.

Rule-Based Budget Risk
Budget risk was implemented using rule-based logic instead of a second ML model. This reduces unnecessary complexity and makes the result easier to explain and validate.

Local API Deployment
FastAPI and Swagger are used to demonstrate model serving locally without requiring a full dashboard or production cloud environment.

Automated Validation
pytest and GitHub Actions are used to verify the ML pipeline, scoring logic, API behavior, input validation, and model metadata.

Limitations
Current limitations include:

The model is trained using synthetic data

Transaction categorization relies mainly on transaction descriptions

Budget risk is rule-based rather than ML-based

The system does not support authentication

The system does not connect to real banks

The API currently runs locally

No production database is used

No polished dashboard is included

Monitoring is limited to request logs, model metrics, and test output

Deployment Strategy
The current prototype runs locally. A future deployment could use:

FastAPI for model serving

Docker for containerization

AWS S3 for datasets and model artifacts

AWS RDS PostgreSQL for transaction and prediction storage

AWS EC2 or Elastic Beanstalk for API hosting

AWS CloudWatch for logs and monitoring

MLflow for experiment and model tracking

GitHub Actions for automated testing and deployment

The local implementation demonstrates the required architecture and provides a foundation for a future cloud deployment.

Ethical and Privacy Considerations
PacerML was designed to reduce financial data privacy risks.

The project:

Uses synthetic data

Does not collect bank credentials

Does not collect account numbers

Does not collect Social Security numbers

Does not connect to real banking institutions

Avoids unnecessary personally identifiable information

Uses explainable scoring logic

Documents limitations of synthetic model performance

Predictions and financial health grades should be treated as informational guidance rather than professional financial advice.

Project Status
PacerML currently provides a working end-to-end MLOps proof of concept.

The system can:

Generate synthetic transaction data

Preprocess and validate transaction records

Train and evaluate a transaction categorization model

Save a reusable model artifact

Save model metadata

Predict transaction categories

Calculate budget risk

Generate financial health scores and grades

Serve predictions through FastAPI

Validate incoming API requests

Log API request performance

Run automated tests

Execute continuous integration through GitHub Actions

Future Improvements
Possible future improvements include:

More diverse transaction data

Realistic anonymized public datasets

Model comparison against Random Forest or Naive Bayes

Prediction confidence scores

Batch CSV upload

Simple user dashboard

Docker containerization

AWS S3 artifact storage

PostgreSQL database integration

MLflow experiment tracking

Model drift detection

Automated retraining

Production cloud deployment


ok just put everything in an .md format, but paste in a .txt box for me

# PacerML

PacerML is a local MLOps budgeting prototype that uses transaction data to generate financial insights. The project focuses on transaction categorization, budget risk scoring, and financial health grading.

This project was created for SWE-452 as a practical proof of concept. The goal is not to build a full banking application or polished financial dashboard. Instead, PacerML demonstrates the core machine learning and MLOps workflow behind a budgeting-focused system.

## Project Overview

PacerML generates sample transaction data, cleans and preprocesses it, trains a baseline machine learning model, predicts transaction categories, calculates budget risk, and assigns a financial health score and letter grade.

The current prototype includes:

- Synthetic transaction dataset generation
- Transaction data preprocessing and validation
- Baseline transaction categorization model
- Model evaluation using accuracy and weighted F1 score
- Saved model artifact
- Model metadata and version information
- Category prediction logic
- Rule-based budget risk scoring
- Financial health score and A-F grade logic
- FastAPI backend
- Swagger API documentation
- API request logging and response-time tracking
- Pydantic input validation
- Automated tests using pytest
- GitHub Actions continuous integration
- Local command-line demo

## Current Scope

PacerML focuses on the core ML and MLOps workflow. The following features are intentionally outside the current implementation scope:

- Full user authentication
- Real bank account integration
- Real personal financial data
- Production-scale cloud infrastructure
- Polished dashboard UI
- Advanced model retraining automation
- Full-scale monitoring and alerting
- Production deployment to AWS

These features may be considered future enhancements. The current implementation remains practical, testable, explainable, and appropriate for a course-based MLOps prototype.

## Project Structure

```text
pacerml/
├── app/
│   └── main.py
├── data/
│   └── sample_transactions.csv
├── models/
│   ├── category_model.pkl
│   └── model_metadata.json
├── src/
│   ├── budget_risk.py
│   ├── demo.py
│   ├── generate_dataset.py
│   ├── health_score.py
│   ├── predict.py
│   ├── preprocess.py
│   └── train_model.py
├── tests/
│   ├── test_api.py
│   ├── test_metadata.py
│   └── test_outputs.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
Technology Stack
Python

pandas

NumPy

scikit-learn

joblib

FastAPI

Uvicorn

Pydantic

HTTPX

pytest

GitHub

GitHub Actions

Setup Instructions
Clone the repository:

git clone https://github.com/YOUR_USERNAME/pacerml.git
cd pacerml
Install dependencies:

python3 -m pip install -r requirements.txt
Optional virtual environment setup:

python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
Generate the Synthetic Dataset
PacerML uses synthetic data instead of real financial data to avoid privacy and security concerns.

Run:

python3 src/generate_dataset.py
This creates a balanced dataset containing 250 transactions across the following categories:

food

transportation

subscriptions

shopping

utilities

entertainment

housing

healthcare


Library
/
SDLC2
/
README.md


# PacerML

PacerML is a local MLOps budgeting prototype that uses transaction data to generate financial insights. The project focuses on transaction categorization, budget risk scoring, and financial health grading.

This project was created for SWE-452 as a practical proof of concept. The goal is not to build a full banking application or polished financial dashboard. Instead, PacerML demonstrates the core machine learning and MLOps workflow behind a budgeting-focused system.

## Project Overview

PacerML generates sample transaction data, cleans and preprocesses it, trains a baseline machine learning model, predicts transaction categories, calculates budget risk, and assigns a financial health score and letter grade.

The current prototype includes:

- Synthetic transaction dataset generation
- Transaction data preprocessing and validation
- Baseline transaction categorization model
- Model evaluation using accuracy and weighted F1 score
- Saved model artifact
- Model metadata and version information
- Category prediction logic
- Rule-based budget risk scoring
- Financial health score and A-F grade logic
- FastAPI backend
- Swagger API documentation
- API request logging and response-time tracking
- Pydantic input validation
- Automated tests using pytest
- GitHub Actions continuous integration
- Local command-line demo

## Current Scope

PacerML focuses on the core ML and MLOps workflow. The following features are intentionally outside the current implementation scope:

- Full user authentication
- Real bank account integration
- Real personal financial data
- Production-scale cloud infrastructure
- Polished dashboard UI
- Advanced model retraining automation
- Full-scale monitoring and alerting
- Production deployment to AWS

These features may be considered future enhancements. The current implementation remains practical, testable, explainable, and appropriate for a course-based MLOps prototype.

## Project Structure

```text
pacerml/
├── app/
│   └── main.py
├── data/
│   └── sample_transactions.csv
├── models/
│   ├── category_model.pkl
│   └── model_metadata.json
├── src/
│   ├── budget_risk.py
│   ├── demo.py
│   ├── generate_dataset.py
│   ├── health_score.py
│   ├── predict.py
│   ├── preprocess.py
│   └── train_model.py
├── tests/
│   ├── test_api.py
│   ├── test_metadata.py
│   └── test_outputs.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Technology Stack

- Python
- pandas
- NumPy
- scikit-learn
- joblib
- FastAPI
- Uvicorn
- Pydantic
- HTTPX
- pytest
- GitHub
- GitHub Actions

## Setup Instructions

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/pacerml.git
cd pacerml
```

Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Optional virtual environment setup:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Generate the Synthetic Dataset

PacerML uses synthetic data instead of real financial data to avoid privacy and security concerns.

Run:

```bash
python3 src/generate_dataset.py
```

This creates a balanced dataset containing 250 transactions across the following categories:

- food
- transportation
- subscriptions
- shopping
- utilities
- entertainment
- housing
- healthcare
- income
- savings

The generated dataset is saved to:

```text
data/sample_transactions.csv
```

## Preprocess the Data

Run:

```bash
python3 src/preprocess.py
```

The preprocessing pipeline:

- Validates required columns
- Removes duplicate records
- Handles missing values
- Standardizes transaction descriptions
- Standardizes category and transaction type labels
- Converts transaction dates
- Converts numeric fields
- Removes invalid budget values
- Creates date-based features

## Train the Model

Run:

```bash
python3 src/train_model.py
```

The transaction categorization model uses:

- TF-IDF vectorization for text feature extraction
- Logistic Regression for classification
- A stratified train-test split
- Accuracy and weighted F1 score for evaluation

Current model performance:

```text
Accuracy: 0.83
Weighted F1 Score: 0.83
```

The trained model is saved to:

```text
models/category_model.pkl
```

## Model Metadata

Each training run also creates a metadata artifact:

```text
models/model_metadata.json
```

The metadata file includes:

- Model name
- Model version
- Model type
- Feature extraction method
- Dataset path
- Dataset size
- Training timestamp
- Accuracy
- Weighted F1 score
- Supported categories

This provides basic model versioning, reproducibility, and traceability.

## Run Category Predictions

Run:

```bash
python3 src/predict.py
```

This loads the saved model artifact and predicts categories for new transaction descriptions.

Example output:

```text
Starbucks Latte -> food
Chevron Fuel Station -> transportation
Amazon Online Order -> shopping
Electric Utility Payment -> utilities
Monthly Rent -> housing
Payroll Deposit -> income
```

## Run Budget Risk Scoring

Run:

```bash
python3 src/budget_risk.py
```

Budget risk is classified as:

- Low
- Medium
- High

The rule-based scoring logic compares actual budget usage against expected budget usage based on the current day of the month.

This approach was selected because it is explainable, testable, and appropriate for the current prototype.

## Run Financial Health Scoring

Run:

```bash
python3 src/health_score.py
```

The financial health scoring system returns:

- Financial health score from 0 to 100
- Financial health grade from A to F
- Budget risk level

Grade scale:

```text
A: 90-100
B: 80-89
C: 70-79
D: 60-69
F: Below 60
```

The scoring logic considers:

- Total expenses
- Monthly budget
- Total income
- Total savings
- Current day of the month
- Budget risk
- Expense-to-income ratio
- Savings rate

## Run the Command-Line Demo

Run:

```bash
python3 src/demo.py
```

The demo script shows:

1. Transaction category predictions
2. Budget risk summary
3. Financial health summary

## Run the API

Train the model before starting the API:

```bash
python3 src/train_model.py
```

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Open Swagger API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Confirms the API is running |
| POST | `/categorize` | Predicts a transaction category |
| POST | `/budget-risk` | Returns Low, Medium, or High budget risk |
| POST | `/financial-health` | Returns financial health score, grade, and risk |

## Example Category Request

```json
{
  "description": "Starbucks Latte"
}
```

Example response:

```json
{
  "description": "Starbucks Latte",
  "predicted_category": "food"
}
```

## Example Budget Risk Request

```json
{
  "total_expenses": 1600,
  "monthly_budget": 2500,
  "current_day": 15,
  "days_in_month": 30
}
```

Example response:

```json
{
  "total_expenses": 1600,
  "monthly_budget": 2500,
  "remaining_budget": 900,
  "actual_usage_percent": 64,
  "expected_usage_percent": 50,
  "risk_level": "Medium"
}
```

## Example Financial Health Request

```json
{
  "total_expenses": 1600,
  "monthly_budget": 2500,
  "total_income": 3000,
  "total_savings": 200,
  "current_day": 15,
  "days_in_month": 30
}
```

Example response:

```json
{
  "total_expenses": 1600,
  "monthly_budget": 2500,
  "total_income": 3000,
  "total_savings": 200,
  "financial_health_score": 80,
  "financial_health_grade": "B",
  "budget_risk": "Medium"
}
```

## API Validation

Pydantic request models validate incoming API data before it reaches the scoring logic.

Current validation includes:

- Transaction descriptions cannot be empty
- Expenses cannot be negative
- Monthly budgets must be greater than zero
- Income cannot be negative
- Savings cannot be negative
- Current day must be between 1 and 31
- Days in the month must be between 28 and 31

Invalid requests return a structured HTTP 422 validation response.

## Logging and Monitoring

PacerML includes basic structured API request logging.

Each API request records:

- HTTP method
- Endpoint path
- Response status code
- Response duration in milliseconds

Example:

```text
2026-07-26 15:30:00 | INFO | pacerml-api | POST /categorize | status=200 | duration_ms=3.82
```

This provides lightweight observability for the local prototype. Future improvements could include MLflow, structured log files, model drift monitoring, and AWS CloudWatch.

## Automated Testing

Run the complete test suite with:

```bash
python3 -m pytest
```

Current result:

```text
25 passed
```

The tests validate:

- Preprocessing output
- Budget risk labels
- Budget risk summary fields
- Financial health score range
- Score-to-grade conversion
- Financial health summary fields
- API health endpoint
- Category prediction endpoint
- Budget risk endpoint
- Financial health endpoint
- Invalid API request rejection
- Model metadata file creation
- Model metadata required fields
- Model version information
- Dataset size
- Model performance thresholds
- Supported transaction categories

Dependency deprecation warnings may appear during testing, but they do not affect the successful test result.

## Continuous Integration

GitHub Actions provides automated continuous integration.

The CI workflow:

1. Checks out the repository
2. Sets up Python
3. Installs dependencies
4. Generates the synthetic dataset
5. Trains the transaction categorization model
6. Creates the model and metadata artifacts
7. Runs the complete pytest suite

The workflow helps ensure that the code, model pipeline, API, and automated tests continue to work after repository changes.

## Current Project Results

| Criteria | Target | Current Result | Status |
|---|---:|---:|---|
| Dataset size | 200+ rows | 250 rows | Met |
| Model accuracy | At least 0.80 | 0.83 | Met |
| Weighted F1 score | At least 0.80 | 0.83 | Met |
| API endpoints | 4 | 4 implemented | Met |
| Automated tests | All pass | 25 passed | Met |
| CI workflow | Successful run | Passed | Met |
| Model artifact | Saved and reusable | Implemented | Met |
| Model metadata | Versioned metadata file | Implemented | Met |
| Input validation | Reject invalid requests | Implemented | Met |
| API logging | Method, path, status, duration | Implemented | Met |

## Design Decisions

### Synthetic Data

Synthetic transaction data was selected to avoid using real financial records, banking credentials, account numbers, or personally identifiable information.

### Baseline Classification Model

TF-IDF and Logistic Regression were selected because they provide a simple, explainable, and effective baseline for transaction description classification.

### Rule-Based Budget Risk

Budget risk was implemented using rule-based logic instead of a second ML model. This reduces unnecessary complexity and makes the result easier to explain and validate.

### Local API Deployment

FastAPI and Swagger are used to demonstrate model serving locally without requiring a full dashboard or production cloud environment.

### Automated Validation

pytest and GitHub Actions are used to verify the ML pipeline, scoring logic, API behavior, input validation, and model metadata.

## Limitations

Current limitations include:

- The model is trained using synthetic data
- Transaction categorization relies mainly on transaction descriptions
- Budget risk is rule-based rather than ML-based
- The system does not support authentication
- The system does not connect to real banks
- The API currently runs locally
- No production database is used
- No polished dashboard is included
- Monitoring is limited to request logs, model metrics, and test output

## Deployment Strategy

The current prototype runs locally. A future deployment could use:

- FastAPI for model serving
- Docker for containerization
- AWS S3 for datasets and model artifacts
- AWS RDS PostgreSQL for transaction and prediction storage
- AWS EC2 or Elastic Beanstalk for API hosting
- AWS CloudWatch for logs and monitoring
- MLflow for experiment and model tracking
- GitHub Actions for automated testing and deployment

The local implementation demonstrates the required architecture and provides a foundation for a future cloud deployment.

## Ethical and Privacy Considerations

PacerML was designed to reduce financial data privacy risks.

The project:

- Uses synthetic data
- Does not collect bank credentials
- Does not collect account numbers
- Does not collect Social Security numbers
- Does not connect to real banking institutions
- Avoids unnecessary personally identifiable information
- Uses explainable scoring logic
- Documents limitations of synthetic model performance

Predictions and financial health grades should be treated as informational guidance rather than professional financial advice.

## Project Status

PacerML currently provides a working end-to-end MLOps proof of concept.

The system can:

- Generate synthetic transaction data
- Preprocess and validate transaction records
- Train and evaluate a transaction categorization model
- Save a reusable model artifact
- Save model metadata
- Predict transaction categories
- Calculate budget risk
- Generate financial health scores and grades
- Serve predictions through FastAPI
- Validate incoming API requests
- Log API request performance
- Run automated tests
- Execute continuous integration through GitHub Actions

## Future Improvements

Possible future improvements include:

- More diverse transaction data
- Realistic anonymized public datasets
- Model comparison against Random Forest or Naive Bayes
- Prediction confidence scores
- Batch CSV upload
- Simple user dashboard
- Docker containerization
- AWS S3 artifact storage
- PostgreSQL database integration
- MLflow experiment tracking
- Model drift detection
- Automated retraining
- Production cloud deployment
