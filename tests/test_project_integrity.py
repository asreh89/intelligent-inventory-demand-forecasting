"""
Automated integrity tests for the
Intelligent Inventory & Demand Forecasting System.

Author: Mohammed Asrih
"""

import json
import numpy as np
import pandas as pd
import pytest

from pathlib import Path


# Project paths
ROOT_PATH = Path(__file__).resolve().parents[1]

PROCESSED_PATH = ROOT_PATH / "data" / "processed"
REPORTS_PATH = ROOT_PATH / "reports"
CONFIG_PATH = ROOT_PATH / "configs"


# Reusable inventory dataset
@pytest.fixture(scope="module")
def inventory():

    return pd.read_parquet(
        PROCESSED_PATH / "inventory_plan.parquet"
    )


# Test 1: Required project files
def test_required_files():

    required_files = [
        PROCESSED_PATH / "retail_summary.json",
        PROCESSED_PATH / "daily_product_demand.parquet",
        PROCESSED_PATH / "forecasting_features.parquet",
        PROCESSED_PATH / "train_data.parquet",
        PROCESSED_PATH / "validation_data.parquet",
        PROCESSED_PATH / "test_data.parquet",
        PROCESSED_PATH / "inventory_plan.parquet",
        REPORTS_PATH / "abc_class_summary.csv",
        REPORTS_PATH / "abc_product_classification.csv",
        REPORTS_PATH / "daily_test_metrics.csv",
        REPORTS_PATH / "lead_test_metrics.csv",
        CONFIG_PATH / "forecast_config.json",
        CONFIG_PATH / "inventory_config.json"
    ]

    for file_path in required_files:
        assert file_path.exists(), f"Missing file: {file_path}"


# Test 2: ABC classification
def test_abc_classification():

    abc = pd.read_csv(
        REPORTS_PATH / "abc_class_summary.csv"
    )

    assert abc["Product_Count"].sum() == 3907

    assert set(abc["ABC_Class"]) == {"A", "B", "C"}

    assert np.isclose(
        abc["Revenue_Percentage"].sum(),
        100,
        atol=0.02
    )


# Test 3: Chronological data splitting
def test_chronological_split():

    train = pd.read_parquet(
        PROCESSED_PATH / "train_data.parquet"
    )

    validation = pd.read_parquet(
        PROCESSED_PATH / "validation_data.parquet"
    )

    test = pd.read_parquet(
        PROCESSED_PATH / "test_data.parquet"
    )

    assert train["Date"].max() < validation["Date"].min()

    assert validation["Date"].max() < test["Date"].min()

    assert len(validation) == 280
    assert len(test) == 280


# Test 4: Product coverage
def test_inventory_product_coverage(inventory):

    assert len(inventory) == 10

    assert inventory["StockCode"].is_unique

    assert inventory["Description"].notna().all()


# Test 5: Non-negative quantities
def test_inventory_quantities(inventory):

    quantity_columns = [
        "Current_Stock",
        "Forecast_Units",
        "Safety_Stock",
        "Reorder_Point",
        "Target_Stock",
        "Recommended_Order_Qty",
        "Excess_Stock"
    ]

    assert inventory[quantity_columns].notna().all().all()

    assert (inventory[quantity_columns] >= 0).all().all()


# Test 6: Reorder point consistency
def test_reorder_points(inventory):

    expected = (
        inventory["Forecast_Units"]
        + inventory["Safety_Stock"]
    )

    assert np.array_equal(
        inventory["Reorder_Point"],
        expected
    )

    assert (
        inventory["Target_Stock"]
        >= inventory["Reorder_Point"]
    ).all()


# Test 7: Replenishment policy
def test_replenishment_policy(inventory):

    requires_order = (
        inventory["Inventory_Position"]
        <= inventory["Reorder_Point"]
    )

    expected_orders = np.where(
        requires_order,
        (
            inventory["Target_Stock"]
            - inventory["Inventory_Position"]
        ).clip(lower=0),
        0
    )

    assert np.array_equal(
        inventory["Recommended_Order_Qty"],
        expected_orders
    )


# Test 8: Baseline inventory KPIs
def test_inventory_baseline(inventory):

    assert inventory["Current_Stock"].sum() == 23950

    assert inventory["Safety_Stock"].sum() == 12900

    assert inventory["Recommended_Order_Qty"].sum() == 16731

    assert inventory["Excess_Stock"].sum() == 2767

    assert (
        inventory["Recommended_Order_Qty"] > 0
    ).sum() == 5


# Test 9: Forecast evaluation consistency
def test_forecast_metrics():

    with open(
        CONFIG_PATH / "forecast_config.json",
        encoding="utf-8"
    ) as file:

        config = json.load(file)

    daily = pd.read_csv(
        REPORTS_PATH / "daily_test_metrics.csv"
    )

    lead = pd.read_csv(
        REPORTS_PATH / "lead_test_metrics.csv"
    )

    daily_wape = daily.loc[
        daily["Model"] == "XGBoost Tuned",
        "WAPE"
    ].iloc[0]

    lead_wape = lead.loc[
        lead["Model"] == "Four-Week Average",
        "WAPE"
    ].iloc[0]

    assert np.isclose(
        daily_wape,
        config["daily_test_wape"],
        atol=0.01
    )

    assert np.isclose(
        lead_wape,
        config["inventory_test_wape"],
        atol=0.01
    )


# Test 10: Inventory status classification
def test_inventory_status(inventory):

    expected_counts = {
        "Healthy": 4,
        "Stockout": 1,
        "High Stockout Risk": 2,
        "Reorder Required": 2,
        "Potential Overstock": 1
    }

    actual_counts = (
        inventory["Inventory_Status"]
        .value_counts()
        .to_dict()
    )

    assert actual_counts == expected_counts

# Test 11: Retail summary integrity
def test_retail_summary():

    with open(
        PROCESSED_PATH / "retail_summary.json",
        encoding="utf-8"
    ) as file:

        summary = json.load(file)

    assert summary["total_transactions"] == 522538

    assert summary["total_products"] == 3907

    assert summary["total_units_sold"] == 5406177

    assert np.isclose(
        summary["gross_sales_revenue"],
        10001566.12,
        rtol=0,
        atol=0.01
    )