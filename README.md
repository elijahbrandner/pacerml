# PacerML

PacerML is a local MLOps budgeting prototype that categorizes transactions, evaluates budget risk, and assigns a financial health score and letter grade.

The project was created for SWE-452 as a practical proof of concept. It demonstrates an end-to-end machine learning workflow without requiring real banking data, a production dashboard, or full cloud deployment.

## Project Overview

PacerML can:

- Generate synthetic transaction data
- Clean and preprocess transaction records
- Train a transaction categorization model
- Evaluate model accuracy and weighted F1 score
- Save a reusable model artifact
- Generate model metadata
- Predict transaction categories
- Calculate budget risk
- Assign a financial health score and A-F grade
- Serve results through FastAPI
- Validate API inputs
- Log API requests and response times
- Run automated tests
- Execute continuous integration through GitHub Actions

## Current Results

| Criteria | Result |
|---|---:|
| Dataset size | 250 transactions |
| Transaction categories | 10 |
| Model accuracy | 0.83 |
| Weighted F1 score | 0.83 |
| API endpoints | 4 |
| Automated tests | 25 passed |
| GitHub Actions | Passed |
| Model artifact | Generated |
| Model metadata | Generated |

## Project Scope

The completed prototype includes:

- Synthetic transaction dataset generation
- Transaction preprocessing and validation
- TF-IDF text feature extraction
- Logistic Regression classification
- Model evaluation
- Saved model artifact
- Model metadata and version tracking
- Rule-based budget risk scoring
- Financial health scoring and grading
- FastAPI endpoints
- Swagger API documentation
- Pydantic input validation
- API request logging
- Response-time tracking
- pytest automated testing
- GitHub Actions continuous integration
- Command-line demonstration scripts

The following features are outside the current scope:

- Full user authentication
- Real bank account integration
- Real personal financial data
- Production database
- Polished dashboard
- Production AWS deployment
- Advanced model retraining
- Full-scale model drift monitoring
- Automated cloud deployment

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

PacerML uses synthetic data instead of real financial records.

Run:

```bash
python3 src/generate_dataset.py
```

This generates 250 labeled transactions across the following categories:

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

The dataset is saved to:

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
- Standardizes category labels
- Standardizes transaction types
- Converts transaction dates
- Converts numeric values
- Removes invalid budget values
- Creates date-based features

## Train the Model

Run:

```bash
python3 src/train_model.py
```

The model uses:

- TF-IDF for text feature extraction
- Logistic Regression for classification
- A stratified train-test split
- Accuracy for evaluation
- Weighted F1 score for evaluation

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

Each training run also generates:

```text
models/model_metadata.json
```

The metadata file stores:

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

The rule-based logic compares actual budget usage against expected usage based on the current day of the month.

## Run Financial Health Scoring

Run:

```bash
python3 src/health_score.py
```

The financial health system returns:

- Financial health score from 0 to 100
- Letter grade from A to F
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
- Current day
- Budget risk
- Expense-to-income ratio
- Savings rate

## Run the Full Command-Line Demo

Run:

```bash
python3 src/demo.py
```

The demo shows:

1. Transaction category predictions
2. Budget risk summary
3. Financial health summary

## Run the API

Train the model first:

```bash
python3 src/train_model.py
```

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Open Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Confirms the API is running |
| POST | `/categorize` | Predicts a transaction category |
| POST | `/budget-risk` | Returns budget risk |
| POST | `/financial-health` | Returns score, grade, and risk |

## Health Endpoint

Request:

```http
GET /health
```

Example response:

```json
{
  "status": "ok",
  "message": "PacerML API is running."
}
```

## Category Prediction

Example request:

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

## Budget Risk Prediction

Example request:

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

## Financial Health Prediction

Example request:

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

## API Input Validation

Pydantic validates request data before it reaches the prediction and scoring logic.

Current validation rules include:

- Transaction descriptions cannot be empty
- Expenses cannot be negative
- Monthly budgets must be greater than zero
- Income cannot be negative
- Savings cannot be negative
- Current day must be between 1 and 31
- Days in the month must be between 28 and 31

Invalid requests return an HTTP 422 validation response.

## Logging and Monitoring

The FastAPI application records:

- HTTP method
- Endpoint path
- Response status code
- Response duration in milliseconds

Example log:

```text
2026-07-26 15:30:00 | INFO | pacerml-api | POST /categorize | status=200 | duration_ms=3.82
```

The current project uses lightweight monitoring through:

- API request logs
- Response-time logs
- Model training metrics
- Classification reports
- pytest results
- GitHub Actions results

## Automated Testing

Run the full test suite:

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
- Grade conversion
- Financial health summary fields
- Health endpoint
- Category prediction endpoint
- Budget risk endpoint
- Financial health endpoint
- Invalid API requests
- Model metadata file creation
- Required metadata fields
- Model version information
- Dataset size
- Accuracy threshold
- Weighted F1 threshold
- Supported categories

Dependency deprecation warnings may appear during testing, but they do not affect the passing result.

## Continuous Integration

GitHub Actions provides continuous integration for PacerML.

The workflow:

1. Checks out the repository
2. Sets up Python
3. Installs dependencies
4. Generates the synthetic dataset
5. Trains the model
6. Creates the model artifact
7. Creates model metadata
8. Runs the complete pytest suite

The workflow currently passes on the `main` branch.

## Design Decisions

### Synthetic Data

Synthetic data was used to avoid collecting real financial records, account numbers, banking credentials, or personally identifiable information.

### TF-IDF and Logistic Regression

TF-IDF and Logistic Regression were selected because they are simple, explainable, and effective for baseline text classification.

### Rule-Based Budget Risk

Budget risk uses rule-based logic instead of a second machine learning model. This reduces complexity and makes the result easier to explain and test.

### Rule-Based Financial Health Scoring

The financial health score uses budget usage, income, expenses, savings, and spending pace. This provides an explainable A-F grade.

### FastAPI and Swagger

FastAPI provides local model serving, while Swagger provides a visual testing interface without requiring a full frontend dashboard.

### pytest and GitHub Actions

pytest validates the code, API, model metadata, and scoring outputs. GitHub Actions automatically verifies the project after repository changes.

## Challenges Addressed

The original dataset contained only 50 transactions and produced weak model performance.

The dataset was expanded to 250 balanced transactions, improving the model to:

```text
Accuracy: 0.83
Weighted F1 Score: 0.83
```

Other challenges included:

- Preventing scope creep
- Avoiding real financial data
- Handling invalid API requests
- Tracking model information
- Adding lightweight monitoring
- Automating test execution
- Maintaining a stable `main` branch

## Limitations

Current limitations include:

- The model uses synthetic data
- Transaction categorization relies mainly on descriptions
- Budget risk is rule-based
- Financial health scoring is rule-based
- The API runs locally
- No authentication is included
- No bank integration is included
- No production database is included
- No dashboard is included
- No production cloud deployment is included
- Monitoring is limited to logs, metrics, tests, and CI

## Deployment Strategy

The current PacerML system runs locally through FastAPI and Uvicorn.

A future production deployment could use:

- Docker for containerization
- AWS S3 for datasets and model artifacts
- AWS RDS PostgreSQL for transaction data
- AWS EC2 or Elastic Beanstalk for API hosting
- AWS CloudWatch for logs and monitoring
- MLflow for experiment tracking
- GitHub Actions for automated deployment

These services are part of the future deployment strategy and are not currently implemented.

## Ethical and Privacy Considerations

PacerML was designed to reduce privacy risks.

The project:

- Uses synthetic data
- Does not collect bank credentials
- Does not collect account numbers
- Does not collect Social Security numbers
- Does not connect to financial institutions
- Does not use real personal financial data
- Uses explainable scoring logic
- Documents the limitations of synthetic data

Budget risk and financial health results are intended as informational guidance and not professional financial advice.

## Project Outcomes

The completed PacerML system can:

- Generate synthetic transaction data
- Preprocess and validate transactions
- Train a machine learning model
- Evaluate model performance
- Save a model artifact
- Save model metadata
- Predict transaction categories
- Calculate budget risk
- Generate financial health scores
- Assign A-F grades
- Serve predictions through FastAPI
- Validate request data
- Log API requests
- Measure response times
- Run 25 automated tests
- Execute continuous integration

## Future Improvements

Possible future improvements include:

- More diverse transaction data
- Anonymized public transaction datasets
- Prediction confidence scores
- Random Forest comparison
- Naive Bayes comparison
- Batch CSV uploads
- User correction feedback
- Simple dashboard
- Docker containerization
- AWS S3 storage
- PostgreSQL integration
- MLflow experiment tracking
- Model drift detection
- Automated retraining
- Production cloud deployment

## Demo Video

Final PacerML Demo:

[Insert Final YouTube Link]

## Author

Elijah Brandner

Grand Canyon University  
SWE-452: Software Development Life Cycle  
Professor Woodward