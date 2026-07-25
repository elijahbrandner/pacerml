"""
main.py

FastAPI backend for the PacerML prototype.

This API exposes the core PacerML functionality through local endpoints:
- Health check
- Transaction category prediction
- Budget risk scoring
- Financial health scoring

The API also records basic request logs, including the endpoint, response status,
and response time.
"""

import logging
import sys
import time
from pathlib import Path

from fastapi import FastAPI, Request
from pydantic import BaseModel, Field

# Configure application logging.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger("pacerml-api")

# Allows this file to import modules from the src folder.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
sys.path.append(str(SRC_PATH))

from budget_risk import summarize_budget_risk
from health_score import summarize_financial_health
from predict import predict_category


app = FastAPI(
    title="PacerML API",
    description=(
        "Local API service for transaction categorization, budget risk scoring, "
        "and financial health grading."
    ),
    version="1.0.0",
)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    """
    Log each API request with its method, endpoint, status code, and duration.
    """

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


class CategoryRequest(BaseModel):
    """
    Request body for transaction category prediction.
    """

    description: str = Field(
        ...,
        min_length=1,
        examples=["Starbucks Latte"],
    )


class BudgetRiskRequest(BaseModel):
    """
    Request body for budget risk scoring.
    """

    total_expenses: float = Field(
        ...,
        ge=0,
        examples=[1600],
    )

    monthly_budget: float = Field(
        ...,
        gt=0,
        examples=[2500],
    )

    current_day: int = Field(
        ...,
        ge=1,
        le=31,
        examples=[15],
    )

    days_in_month: int = Field(
        default=30,
        ge=28,
        le=31,
        examples=[30],
    )


class FinancialHealthRequest(BaseModel):
    """
    Request body for financial health scoring.
    """

    total_expenses: float = Field(
        ...,
        ge=0,
        examples=[1600],
    )

    monthly_budget: float = Field(
        ...,
        gt=0,
        examples=[2500],
    )

    total_income: float = Field(
        ...,
        ge=0,
        examples=[3000],
    )

    total_savings: float = Field(
        ...,
        ge=0,
        examples=[200],
    )

    current_day: int = Field(
        ...,
        ge=1,
        le=31,
        examples=[15],
    )

    days_in_month: int = Field(
        default=30,
        ge=28,
        le=31,
        examples=[30],
    )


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