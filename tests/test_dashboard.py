"""
Automated dashboard tests for the
Intelligent Inventory & Demand Forecasting System.

Author: Mohammed Asrih
"""

import pytest

from pathlib import Path
from streamlit.testing.v1 import AppTest


# Define application path
ROOT_PATH = Path(__file__).resolve().parents[1]

APP_PATH = ROOT_PATH / "dashboard" / "app.py"


# Initialize Streamlit application
@pytest.fixture
def app():

    return AppTest.from_file(
        str(APP_PATH),
        default_timeout=60
    ).run()


# Test all six dashboard pages
@pytest.mark.parametrize(
    "page_name",
    [
        "Executive Overview",
        "Demand Forecasting",
        "ABC Inventory Analysis",
        "Inventory Optimization",
        "What-If Simulator",
        "Model Performance"
    ]
)
def test_dashboard_pages(app, page_name):

    assert len(app.exception) == 0

    app.sidebar.radio[0].set_value(page_name).run()

    # Verify page runs without exceptions
    assert len(app.exception) == 0

    # Verify correct page is displayed
    headers = [
        header.value
        for header in app.header
    ]

    assert page_name in headers


# Test baseline scenario
def test_simulator_baseline(app):

    app.sidebar.radio[0].set_value(
        "What-If Simulator"
    ).run()

    assert len(app.exception) == 0

    metrics = {
        metric.label: metric.value
        for metric in app.metric
    }

    assert metrics["Products Requiring Orders"] == "5"

    assert metrics["Recommended Order Units"] == "16,731"

    assert metrics["Safety Stock Units"] == "12,900"

    assert metrics["Potential Excess Units"] == "2,767"


# Test simulator interaction
def test_simulator_interaction(app):

    app.sidebar.radio[0].set_value(
        "What-If Simulator"
    ).run()

    # Increase supplier lead time
    lead_time_slider = next(
        slider for slider in app.slider
        if slider.label == "Supplier Lead Time (Days)"
    )

    lead_time_slider.set_value(14)

    # Increase customer demand
    demand_slider = next(
        slider for slider in app.slider
        if slider.label == "Demand Change (%)"
    )

    demand_slider.set_value(25)

    # Recalculate scenario
    app.run()

    assert len(app.exception) == 0

    metrics = {
        metric.label: metric.value
        for metric in app.metric
    }

    scenario_orders = int(
        metrics["Recommended Order Units"].replace(",", "")
    )

    assert scenario_orders > 16731