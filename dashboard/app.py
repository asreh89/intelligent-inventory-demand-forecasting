"""
Intelligent Inventory & Demand Forecasting System

Interactive dashboard for retail demand forecasting,
inventory analysis, and replenishment planning.

Author: Mohammed Asrih
"""
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import json

from pathlib import Path

# Configure dashboard
st.set_page_config(
    page_title="Intelligent Inventory System",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Define project paths
ROOT_PATH = Path(__file__).resolve().parents[1]

PROCESSED_PATH = ROOT_PATH / "data" / "processed"
REPORTS_PATH = ROOT_PATH / "reports"
CONFIG_PATH = ROOT_PATH / "configs"
MODELS_PATH = ROOT_PATH / "models"

# Load Parquet datasets
@st.cache_data
def load_parquet(file_path):
    return pd.read_parquet(file_path)


# Load CSV reports
@st.cache_data
def load_csv(file_path):
    return pd.read_csv(
        file_path,
        dtype={"StockCode": str}
    )


# Load JSON configurations
@st.cache_data
def load_json(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)

# Load project data and reports
try:

    # Retail and inventory datasets
    retail_summary = load_json(
    PROCESSED_PATH / "retail_summary.json"
    )

    daily_demand = load_parquet(
        PROCESSED_PATH / "daily_product_demand.parquet"
    )

    inventory_data = load_parquet(
        PROCESSED_PATH / "inventory_plan.parquet"
    )

    # ABC analysis reports
    abc_products = load_csv(
        REPORTS_PATH / "abc_product_classification.csv"
    )

    abc_summary = load_csv(
        REPORTS_PATH / "abc_class_summary.csv"
    )

    # Forecasting performance reports
    daily_validation_metrics = load_csv(
        REPORTS_PATH / "daily_validation_metrics.csv"
    )

    daily_test_metrics = load_csv(
        REPORTS_PATH / "daily_test_metrics.csv"
    )

    lead_validation_metrics = load_csv(
        REPORTS_PATH / "lead_validation_metrics.csv"
    )

    lead_test_metrics = load_csv(
        REPORTS_PATH / "lead_test_metrics.csv"
    )

    # Forecast predictions
    daily_predictions = load_csv(
        REPORTS_PATH / "daily_test_predictions.csv"
    )

    lead_predictions = load_csv(
        REPORTS_PATH / "lead_test_predictions.csv"
    )

    # Configuration settings
    forecast_config = load_json(
        CONFIG_PATH / "forecast_config.json"
    )

    inventory_config = load_json(
        CONFIG_PATH / "inventory_config.json"
    )

except Exception as error:
    st.error(f"Unable to load project data: {error}")
    st.stop()

# Application header
st.title("📦 Intelligent Inventory & Demand Forecasting")

st.caption(
    "Retail analytics, demand forecasting, "
    "and inventory decision support"
)

# Sidebar navigation
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a page",
    [
        "Executive Overview",
        "Demand Forecasting",
        "ABC Inventory Analysis",
        "Inventory Optimization",
        "What-If Simulator",
        "Model Performance"
    ]
)

st.sidebar.divider()

st.sidebar.caption(
    "Developed by Mohammed Asrih"
)

# Display selected page
# Display selected page
if page == "Executive Overview":

    st.header("Executive Overview")

    st.caption(
        f"Inventory planning date: "
        f"{inventory_config['as_of_date']} | "
        "Simulated inventory snapshot"
    )

    # Calculate business KPIs
    total_revenue = retail_summary["gross_sales_revenue"]

    total_products = retail_summary["total_products"]

    products_to_order = (
        inventory_data["Recommended_Order_Qty"] > 0
    ).sum()

    total_order_units = inventory_data[
        "Recommended_Order_Qty"
    ].sum()

    # Display primary KPIs
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Gross Sales Revenue",
        f"£{total_revenue:,.2f}"
    )

    col2.metric(
        "Total Products",
        f"{total_products:,}"
    )

    col3.metric(
        "Products Requiring Orders",
        f"{products_to_order:,}"
    )

    col4.metric(
        "Recommended Order Units",
        f"{total_order_units:,}"
    )

    st.divider()

    # Calculate inventory KPIs
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Products Monitored",
        len(inventory_data)
    )

    col2.metric(
        "Safety Stock Units",
        f"{inventory_data['Safety_Stock'].sum():,}"
    )

    col3.metric(
        "Potential Excess Units",
        f"{inventory_data['Excess_Stock'].sum():,}"
    )

    col4.metric(
        "7-Day Forecast WAPE",
        f"{forecast_config['inventory_test_wape']:.2f}%"
    )

    st.divider()

    # Create chart layout
    left_col, right_col = st.columns(2)

    with left_col:

        st.subheader("Inventory Health")

        status_summary = (
            inventory_data["Inventory_Status"]
            .value_counts()
            .rename_axis("Status")
            .reset_index(name="Products")
        )

        status_colors = {
            "Healthy": "#16a34a",
            "Reorder Required": "#eab308",
            "High Stockout Risk": "#f97316",
            "Stockout": "#dc2626",
            "Potential Overstock": "#8b5cf6"
        }

        status_fig = px.pie(
            status_summary,
            names="Status",
            values="Products",
            hole=0.55,
            color="Status",
            color_discrete_map=status_colors
        )

        status_fig.update_traces(
            textposition="inside",
            textinfo="percent+value"
        )

        status_fig.update_layout(
            legend=dict(orientation="h"),
            margin=dict(t=20, b=20, l=20, r=20),
            height=400
        )

        st.plotly_chart(
            status_fig,
            width="stretch"
        )

    with right_col:

        st.subheader("Replenishment Priorities")

        reorder_products = inventory_data[
            inventory_data["Recommended_Order_Qty"] > 0
        ].sort_values("Recommended_Order_Qty")

        reorder_fig = px.bar(
            reorder_products,
            x="Recommended_Order_Qty",
            y="Description",
            orientation="h",
            text="Recommended_Order_Qty",
            color_discrete_sequence=["#2563eb"],
            labels={
                "Recommended_Order_Qty": "Order Units",
                "Description": "Product"
            }
        )

        reorder_fig.update_traces(
            textposition="outside"
        )

        reorder_fig.update_layout(
            height=400,
            margin=dict(t=20, b=20, l=20, r=40)
        )

        st.plotly_chart(
            reorder_fig,
            width="stretch"
        )

    st.divider()

    # Display actionable inventory alerts
    st.subheader("Inventory Action Center")

    action_items = inventory_data[
        inventory_data["Inventory_Status"] != "Healthy"
    ][
        [
            "StockCode",
            "Description",
            "Current_Stock",
            "Reorder_Point",
            "Recommended_Order_Qty",
            "Excess_Stock",
            "Inventory_Status",
            "Recommended_Action"
        ]
    ]

    st.dataframe(
        action_items,
        hide_index=True,
        width="stretch"
    )

elif page == "Demand Forecasting":

    st.header("Demand Forecasting")

    st.caption(
        "Historical demand analysis and product-level forecasts"
    )

    # Create product selection options
    product_options = dict(
        zip(
            inventory_data["StockCode"],
            inventory_data["Description"]
        )
    )

    selected_product = st.selectbox(
        "Select a product",
        options=list(product_options.keys()),
        format_func=lambda code: (
            f"{code} - {product_options[code]}"
        )
    )

    # Filter product datasets
    product_history = daily_demand[
        daily_demand["StockCode"] == selected_product
    ].copy()

    product_predictions = daily_predictions[
        daily_predictions["StockCode"] == selected_product
    ].copy()

    product_inventory = inventory_data[
        inventory_data["StockCode"] == selected_product
    ].iloc[0]

    # Convert dates
    product_history["Date"] = pd.to_datetime(
        product_history["Date"]
    )

    product_predictions["Date"] = pd.to_datetime(
        product_predictions["Date"]
    )

    product_history = product_history.sort_values("Date")
    product_predictions = product_predictions.sort_values("Date")

    # Display product KPIs
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Historical Units Sold",
        f"{product_history['Demand'].sum():,.0f}"
    )

    col2.metric(
        "Recent Daily Demand",
        f"{product_inventory['Mean_Daily_Demand']:,.2f}"
    )

    col3.metric(
        "7-Day Forecast",
        f"{product_inventory['Forecast_Units']:,.0f}"
    )

    col4.metric(
        "Safety Stock",
        f"{product_inventory['Safety_Stock']:,.0f}"
    )

    st.divider()

    # Historical demand visualization
    st.subheader("Historical Demand")

    history_fig = go.Figure()

    history_fig.add_trace(
        go.Scatter(
            x=product_history["Date"],
            y=product_history["Demand"],
            mode="lines",
            name="Recorded Demand",
            line=dict(color="#93c5fd", width=1.5)
        )
    )

    history_fig.add_trace(
        go.Scatter(
            x=product_history["Date"],
            y=product_history["Rolling_Mean_28"],
            mode="lines",
            name="28-Day Moving Average",
            line=dict(color="#2563eb", width=3)
        )
    )

    history_fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Units",
        hovermode="x unified",
        height=400
    )

    st.plotly_chart(
        history_fig,
        width="stretch"
    )

    st.divider()

    # Historical test forecast comparison
    st.subheader("Actual vs Predicted Daily Demand")

    st.caption(
        "Historical test period — Tuned XGBoost model"
    )

    forecast_fig = go.Figure()

    forecast_fig.add_trace(
        go.Scatter(
            x=product_predictions["Date"],
            y=product_predictions["Demand"],
            mode="lines+markers",
            name="Actual Demand",
            line=dict(color="#2563eb")
        )
    )

    forecast_fig.add_trace(
        go.Scatter(
            x=product_predictions["Date"],
            y=product_predictions["Predicted"],
            mode="lines+markers",
            name="Predicted Demand",
            line=dict(color="#f97316", dash="dash")
        )
    )

    forecast_fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Units",
        hovermode="x unified",
        height=400
    )

    st.plotly_chart(
        forecast_fig,
        width="stretch"
    )

    # Calculate product-level forecast error
    actual = product_predictions["Demand"]
    predicted = product_predictions["Predicted"]

    mae = np.mean(np.abs(actual - predicted))

    rmse = np.sqrt(
        np.mean((actual - predicted) ** 2)
    )

    wape = (
        np.abs(actual - predicted).sum()
        / actual.abs().sum() * 100
        if actual.abs().sum() > 0
        else np.nan
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("MAE", f"{mae:.2f}")
    col2.metric("RMSE", f"{rmse:.2f}")
    col3.metric("WAPE", f"{wape:.2f}%")

    st.divider()

    # Inventory planning forecast
    st.subheader("Upcoming 7-Day Inventory Forecast")

    st.info(
        f"Forecast period: "
        f"{inventory_config['forecast_start']} to "
        f"{inventory_config['forecast_end']} | "
        f"Method: {inventory_config['forecast_model']}"
    )

    forecast_summary = go.Figure()

    forecast_summary.add_trace(
        go.Bar(
            x=["7-Day Demand"],
            y=[product_inventory["Forecast_Units"]],
            name="Forecast Demand",
            marker_color="#2563eb"
        )
    )

    forecast_summary.add_trace(
        go.Bar(
            x=["7-Day Demand"],
            y=[product_inventory["Safety_Stock"]],
            name="Safety Stock",
            marker_color="#f59e0b"
        )
    )

    forecast_summary.update_layout(
        barmode="stack",
        yaxis_title="Units",
        height=350
    )

    st.plotly_chart(
        forecast_summary,
        width="stretch"
    )

    st.caption(
        "Historical planning simulation. "
        "Recorded sales are used as a proxy for demand. "
        "Safety stock does not guarantee a service level."
    )

elif page == "ABC Inventory Analysis":

    st.header("ABC Inventory Analysis")

    st.caption(
        "Product classification based on gross sales "
        "revenue contribution"
    )

    # Display ABC classification KPIs
    col1, col2, col3 = st.columns(3)

    for column, abc_class in zip(
        [col1, col2, col3],
        ["A", "B", "C"]
    ):

        class_data = abc_summary[
            abc_summary["ABC_Class"] == abc_class
        ].iloc[0]

        column.metric(
            f"Class {abc_class} Products",
            f"{class_data['Product_Count']:,.0f}"
        )

        column.caption(
            f"Revenue contribution: "
            f"{class_data['Revenue_Percentage']:.2f}%"
        )

    st.divider()

    # Define ABC classification colors
    abc_colors = {
        "A": "#2563eb",
        "B": "#f59e0b",
        "C": "#94a3b8"
    }

    left_col, right_col = st.columns(2)

    # Product distribution chart
    with left_col:

        st.subheader("Product Distribution")

        product_fig = px.pie(
            abc_summary,
            names="ABC_Class",
            values="Product_Count",
            color="ABC_Class",
            color_discrete_map=abc_colors,
            hole=0.5
        )

        product_fig.update_traces(
            textinfo="percent+value"
        )

        product_fig.update_layout(height=350)

        st.plotly_chart(
            product_fig,
            width="stretch"
        )

    # Revenue contribution chart
    with right_col:

        st.subheader("Revenue Contribution")

        revenue_fig = px.pie(
            abc_summary,
            names="ABC_Class",
            values="Total_Revenue",
            color="ABC_Class",
            color_discrete_map=abc_colors,
            hole=0.5
        )

        revenue_fig.update_traces(
            textinfo="percent"
        )

        revenue_fig.update_layout(height=350)

        st.plotly_chart(
            revenue_fig,
            width="stretch"
        )

    st.divider()

    # Interactive Pareto analysis
    st.subheader("Pareto Analysis")

    pareto_data = abc_products.sort_values(
        "Total_Revenue",
        ascending=False
    ).reset_index(drop=True).copy()

    pareto_data["Cumulative_Product_Pct"] = (
        (np.arange(len(pareto_data)) + 1)
        / len(pareto_data) * 100
    )

    pareto_data["Cumulative_Revenue_Pct"] = (
        pareto_data["Total_Revenue"].cumsum()
        / pareto_data["Total_Revenue"].sum() * 100
    )

    pareto_fig = go.Figure()

    pareto_fig.add_trace(
        go.Scatter(
            x=pareto_data["Cumulative_Product_Pct"],
            y=pareto_data["Cumulative_Revenue_Pct"],
            mode="lines",
            name="Cumulative Revenue",
            line=dict(color="#2563eb", width=3)
        )
    )

    pareto_fig.add_hline(
        y=80,
        line_dash="dash",
        line_color="#16a34a",
        annotation_text="80% Revenue Threshold"
    )

    pareto_fig.add_hline(
        y=95,
        line_dash="dash",
        line_color="#f59e0b",
        annotation_text="95% Revenue Threshold"
    )

    pareto_fig.update_layout(
        xaxis_title="Cumulative Percentage of Products",
        yaxis_title="Cumulative Revenue Contribution (%)",
        xaxis_range=[0, 100],
        yaxis_range=[0, 105],
        height=450
    )

    st.plotly_chart(
        pareto_fig,
        width="stretch"
    )

    st.divider()

    # ABC classification summary
    st.subheader("ABC Classification Summary")

    st.dataframe(
        abc_summary.round(2),
        hide_index=True,
        width="stretch"
    )

    # Interactive product classification filter
    st.subheader("Explore Product Classifications")

    selected_classes = st.multiselect(
        "Select ABC classes",
        options=["A", "B", "C"],
        default=["A", "B", "C"]
    )

    filtered_products = abc_products[
        abc_products["ABC_Class"].isin(selected_classes)
    ].copy()

    # Product search
    search_term = st.text_input(
        "Search by stock code or product description"
    )

    if search_term:

        filtered_products = filtered_products[
            filtered_products["StockCode"].astype(str)
            .str.contains(
                search_term,
                case=False,
                regex=False,
                na=False
            )
            |
            filtered_products["Description"]
            .str.contains(
                search_term,
                case=False,
                regex=False,
                na=False
            )
        ]

    st.caption(
        f"{len(filtered_products):,} products found"
    )

    st.dataframe(
        filtered_products.sort_values(
            "Total_Revenue",
            ascending=False
        ).round(2),
        hide_index=True,
        width="stretch"
    )

    # Download filtered classification results
    st.download_button(
        label="Download ABC Classification",
        data=filtered_products.to_csv(index=False),
        file_name="abc_classification_filtered.csv",
        mime="text/csv"
    )

elif page == "Inventory Optimization":

    st.header("Inventory Optimization")

    st.caption(
        "Inventory risk monitoring and replenishment planning"
    )

    st.info(
        "Inventory quantities are simulated for this "
        "historical portfolio demonstration."
    )

    # Calculate inventory KPIs
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Current Stock Units",
        f"{inventory_data['Current_Stock'].sum():,}"
    )

    col2.metric(
        "Required Order Units",
        f"{inventory_data['Recommended_Order_Qty'].sum():,}"
    )

    col3.metric(
        "Safety Stock Units",
        f"{inventory_data['Safety_Stock'].sum():,}"
    )

    col4.metric(
        "Potential Excess Units",
        f"{inventory_data['Excess_Stock'].sum():,}"
    )

    st.divider()

    # Display inventory alerts
    st.subheader("Inventory Alerts")

    col1, col2, col3, col4, col5 = st.columns(5)

    statuses = [
        "Stockout",
        "High Stockout Risk",
        "Reorder Required",
        "Healthy",
        "Potential Overstock"
    ]

    for column, status in zip(
        [col1, col2, col3, col4, col5],
        statuses
    ):

        count = (
            inventory_data["Inventory_Status"] == status
        ).sum()

        column.metric(status, int(count))

    st.divider()

    # Inventory status comparison
    st.subheader("Current Inventory vs Planning Targets")

    stock_fig = go.Figure()

    stock_fig.add_trace(
        go.Bar(
            y=inventory_data["Description"],
            x=inventory_data["Current_Stock"],
            name="Current Stock",
            orientation="h",
            marker_color="#2563eb"
        )
    )

    stock_fig.add_trace(
        go.Bar(
            y=inventory_data["Description"],
            x=inventory_data["Reorder_Point"],
            name="Reorder Point",
            orientation="h",
            marker_color="#f59e0b"
        )
    )

    stock_fig.add_trace(
        go.Bar(
            y=inventory_data["Description"],
            x=inventory_data["Target_Stock"],
            name="Target Stock",
            orientation="h",
            marker_color="#16a34a"
        )
    )

    stock_fig.update_layout(
        barmode="group",
        xaxis_title="Inventory Units",
        yaxis_title="Product",
        height=650,
        legend=dict(orientation="h")
    )

    st.plotly_chart(
        stock_fig,
        width="stretch"
    )

    st.divider()

    # Inventory coverage visualization
    st.subheader("Days of Inventory")

    coverage_fig = px.bar(
        inventory_data.sort_values("Days_of_Inventory"),
        x="Days_of_Inventory",
        y="Description",
        orientation="h",
        color="Inventory_Status",
        color_discrete_map={
            "Healthy": "#16a34a",
            "Reorder Required": "#eab308",
            "High Stockout Risk": "#f97316",
            "Stockout": "#dc2626",
            "Potential Overstock": "#8b5cf6"
        },
        labels={
            "Days_of_Inventory": "Days of Inventory",
            "Description": "Product",
            "Inventory_Status": "Inventory Status"
        }
    )

    coverage_fig.add_vline(
        x=inventory_config["lead_time_days"],
        line_dash="dash",
        line_color="#dc2626",
        annotation_text="Supplier Lead Time"
    )

    coverage_fig.update_layout(height=500)

    st.plotly_chart(
        coverage_fig,
        width="stretch"
    )

    st.divider()

    # Interactive replenishment planning
    st.subheader("Replenishment Planning")

    selected_statuses = st.multiselect(
        "Filter by inventory status",
        options=statuses,
        default=statuses
    )

    orders_only = st.checkbox(
        "Show only products requiring replenishment"
    )

    filtered_inventory = inventory_data[
        inventory_data["Inventory_Status"].isin(
            selected_statuses
        )
    ].copy()

    if orders_only:

        filtered_inventory = filtered_inventory[
            filtered_inventory["Recommended_Order_Qty"] > 0
        ]

    # Prioritize urgent inventory actions
    priority_order = {
        "Stockout": 1,
        "High Stockout Risk": 2,
        "Reorder Required": 3,
        "Potential Overstock": 4,
        "Healthy": 5
    }

    filtered_inventory["Priority"] = (
        filtered_inventory["Inventory_Status"]
        .map(priority_order)
    )

    filtered_inventory = filtered_inventory.sort_values(
        ["Priority", "Recommended_Order_Qty"],
        ascending=[True, False]
    )

    display_columns = [
        "StockCode",
        "Description",
        "Current_Stock",
        "Forecast_Units",
        "Safety_Stock",
        "Reorder_Point",
        "Target_Stock",
        "Days_of_Inventory",
        "Recommended_Order_Qty",
        "Excess_Stock",
        "Inventory_Status",
        "Recommended_Action"
    ]

    st.dataframe(
        filtered_inventory[display_columns].round(2),
        hide_index=True,
        width="stretch"
    )

    st.caption(
        f"{len(filtered_inventory)} products displayed"
    )

    # Export replenishment plan
    st.download_button(
        label="Download Replenishment Plan",
        data=filtered_inventory[display_columns]
        .to_csv(index=False),
        file_name="replenishment_plan.csv",
        mime="text/csv"
    )

elif page == "What-If Simulator":

    st.header("What-If Simulator")

    st.caption(
        "Evaluate how changing business assumptions "
        "affects inventory and replenishment decisions."
    )

    # Scenario configuration
    st.subheader("Scenario Settings")

    col1, col2 = st.columns(2)

    with col1:

        scenario_lead_time = st.slider(
            "Supplier Lead Time (Days)",
            min_value=1,
            max_value=28,
            value=int(inventory_config["lead_time_days"])
        )

        demand_change = st.slider(
            "Demand Change (%)",
            min_value=-50,
            max_value=100,
            value=0,
            step=5
        )

    with col2:

        scenario_coverage = st.slider(
            "Additional Inventory Coverage (Days)",
            min_value=0,
            max_value=60,
            value=int(
                inventory_config["additional_coverage_days"]
            )
        )

        safety_stock_multiplier = st.slider(
            "Safety Stock Buffer (%)",
            min_value=0,
            max_value=200,
            value=100,
            step=5
        )

    st.caption(
        "The safety stock adjustment is a scenario assumption, "
        "not a recalibrated service-level estimate."
    )

    # Create independent scenario dataset
    scenario = inventory_data.copy()

    # Calculate adjusted demand
    demand_multiplier = 1 + demand_change / 100

    scenario["Scenario_Daily_Demand"] = (
        scenario["Mean_Daily_Demand"]
        * demand_multiplier
    )

    # Calculate lead-time demand
    scenario["Scenario_Forecast"] = np.ceil(
        (
            scenario["Scenario_Daily_Demand"]
            * scenario_lead_time
        ).round(10)
    ).astype(int)

    # Adjust safety stock
    scenario["Scenario_Safety_Stock"] = np.ceil(
        scenario["Safety_Stock"]
        * safety_stock_multiplier / 100
    ).astype(int)

    # Calculate scenario reorder points
    scenario["Scenario_Reorder_Point"] = (
        scenario["Scenario_Forecast"]
        + scenario["Scenario_Safety_Stock"]
    )

    # Calculate scenario target stock
    scenario["Scenario_Target_Stock"] = np.ceil(
        (
            scenario["Scenario_Daily_Demand"]
            * (scenario_lead_time + scenario_coverage)
            + scenario["Scenario_Safety_Stock"]
        ).round(10)
    ).astype(int)

    # Calculate revised order quantities
    scenario["Scenario_Order_Qty"] = np.where(
        scenario["Inventory_Position"]
        <= scenario["Scenario_Reorder_Point"],
        (
            scenario["Scenario_Target_Stock"]
            - scenario["Inventory_Position"]
        ).clip(lower=0),
        0
    ).astype(int)

    # Calculate excess inventory
    scenario["Scenario_Excess_Stock"] = (
        scenario["Inventory_Position"]
        - scenario["Scenario_Target_Stock"]
    ).clip(lower=0)

    # Classify scenario inventory health
    conditions = [
        scenario["Current_Stock"] == 0,
        scenario["Current_Stock"]
        < scenario["Scenario_Forecast"],
        scenario["Inventory_Position"]
        <= scenario["Scenario_Reorder_Point"],
        scenario["Scenario_Excess_Stock"] > 0
    ]

    choices = [
        "Stockout",
        "High Stockout Risk",
        "Reorder Required",
        "Potential Overstock"
    ]

    scenario["Scenario_Status"] = np.select(
        conditions,
        choices,
        default="Healthy"
    )

    st.divider()

    # Calculate baseline and scenario KPIs
    st.subheader("Scenario Impact")

    baseline_orders = inventory_data[
        "Recommended_Order_Qty"
    ].sum()

    scenario_orders = scenario[
        "Scenario_Order_Qty"
    ].sum()

    baseline_products = (
        inventory_data["Recommended_Order_Qty"] > 0
    ).sum()

    scenario_products = (
        scenario["Scenario_Order_Qty"] > 0
    ).sum()

    baseline_excess = inventory_data[
        "Excess_Stock"
    ].sum()

    scenario_excess = scenario[
        "Scenario_Excess_Stock"
    ].sum()

    baseline_safety = inventory_data[
        "Safety_Stock"
    ].sum()

    scenario_safety = scenario[
        "Scenario_Safety_Stock"
    ].sum()

    # Display scenario KPI comparisons
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Products Requiring Orders",
        f"{scenario_products:,}",
        delta=f"{scenario_products - baseline_products:+,}",
        delta_color="off"
    )

    col2.metric(
        "Recommended Order Units",
        f"{scenario_orders:,}",
        delta=f"{scenario_orders - baseline_orders:+,}",
        delta_color="off"
    )

    col3.metric(
        "Safety Stock Units",
        f"{scenario_safety:,}",
        delta=f"{scenario_safety - baseline_safety:+,}",
        delta_color="off"
    )

    col4.metric(
        "Potential Excess Units",
        f"{scenario_excess:,}",
        delta=f"{scenario_excess - baseline_excess:+,}",
        delta_color="off"
    )

    st.caption(
        "Changes are measured against the original "
        "inventory planning scenario."
    )

    st.divider()

    # Compare original and scenario replenishment
    st.subheader("Baseline vs Scenario Order Quantities")

    scenario_fig = go.Figure()

    scenario_fig.add_trace(
        go.Bar(
            y=scenario["Description"],
            x=scenario["Recommended_Order_Qty"],
            name="Baseline Order",
            orientation="h",
            marker_color="#94a3b8"
        )
    )

    scenario_fig.add_trace(
        go.Bar(
            y=scenario["Description"],
            x=scenario["Scenario_Order_Qty"],
            name="Scenario Order",
            orientation="h",
            marker_color="#2563eb"
        )
    )

    scenario_fig.update_layout(
        barmode="group",
        xaxis_title="Order Units",
        yaxis_title="Product",
        height=600,
        legend=dict(orientation="h")
    )

    st.plotly_chart(
        scenario_fig,
        width="stretch"
    )

    st.divider()

    # Display detailed scenario results
    st.subheader("Scenario Replenishment Plan")

    scenario["Order_Qty_Change"] = (
        scenario["Scenario_Order_Qty"]
        - scenario["Recommended_Order_Qty"]
    )

    scenario_columns = [
        "StockCode",
        "Description",
        "Current_Stock",
        "Scenario_Daily_Demand",
        "Scenario_Forecast",
        "Scenario_Safety_Stock",
        "Scenario_Reorder_Point",
        "Scenario_Target_Stock",
        "Recommended_Order_Qty",
        "Scenario_Order_Qty",
        "Order_Qty_Change",
        "Scenario_Excess_Stock",
        "Scenario_Status"
    ]

    st.dataframe(
        scenario[scenario_columns].round(2),
        hide_index=True,
        width="stretch"
    )

    # Download scenario results
    st.download_button(
        label="Download Scenario Results",
        data=scenario[scenario_columns].to_csv(index=False),
        file_name="inventory_scenario_results.csv",
        mime="text/csv"
    )

    st.warning(
        "Scenario analysis is for decision support only. "
        "It does not account for supplier capacity, "
        "ordering costs, warehouse limits, or variable lead times."
    )

elif page == "Model Performance":

    st.header("Model Performance")

    st.caption(
        "Forecast evaluation, model comparison, "
        "and model selection"
    )

    # Display selected forecasting models
    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Daily Forecasting")

        st.metric(
            "Selected Model",
            "XGBoost Tuned"
        )

        st.metric(
            "Test WAPE",
            f"{forecast_config['daily_test_wape']:.2f}%"
        )

    with col2:

        st.subheader("Inventory Forecasting")

        st.metric(
            "Selected Model",
            "Four-Week Average"
        )

        st.metric(
            "Test WAPE",
            f"{forecast_config['inventory_test_wape']:.2f}%"
        )

    st.info(
        "Lower forecast errors are preferable. "
        "Daily and seven-day forecasting metrics "
        "represent different prediction horizons."
    )

    st.divider()

    # Create forecasting evaluation tabs
    daily_tab, lead_tab, methodology_tab = st.tabs(
        [
            "Daily Forecasting",
            "7-Day Forecasting",
            "Evaluation Methodology"
        ]
    )

    # Reusable performance visualization
    def display_model_performance(
        validation_metrics,
        test_metrics,
        chart_key
    ):

        st.subheader("Validation Performance")

        validation_sorted = validation_metrics.sort_values(
            "WAPE"
        )

        validation_fig = px.bar(
            validation_sorted,
            x="WAPE",
            y="Model",
            orientation="h",
            color="WAPE",
            color_continuous_scale="Blues",
            text="WAPE",
            labels={
                "WAPE": "Weighted Absolute Percentage Error (%)"
            }
        )

        validation_fig.update_traces(
            texttemplate="%{x:.2f}%",
            textposition="outside",
            cliponaxis=False
        )

        validation_fig.update_layout(
            height=400,
            yaxis=dict(autorange="reversed"),
            coloraxis_showscale=False
        )

        st.plotly_chart(
            validation_fig,
            width="stretch",
            key=f"{chart_key}_validation"
        )

        st.dataframe(
            validation_sorted.round(2),
            hide_index=True,
            width="stretch"
        )

        st.divider()

        # Test performance comparison
        st.subheader("Test Performance")

        test_sorted = test_metrics.sort_values("WAPE")

        test_fig = px.bar(
            test_sorted,
            x="WAPE",
            y="Model",
            orientation="h",
            text="WAPE",
            color_discrete_sequence=["#2563eb"],
            labels={
                "WAPE": "Test WAPE (%)"
            }
        )

        test_fig.update_traces(
            texttemplate="%{x:.2f}%",
            textposition="outside",
            cliponaxis=False
        )

        test_fig.update_layout(
            height=350,
            yaxis=dict(autorange="reversed")
        )

        st.plotly_chart(
            test_fig,
            width="stretch",
            key=f"{chart_key}_test"
        )

        st.dataframe(
            test_sorted.round(2),
            hide_index=True,
            width="stretch"
        )

        st.divider()

        # Forecast bias visualization
        st.subheader("Forecast Bias Analysis")

        if "Bias_Pct" in test_sorted.columns:

            bias_data = test_sorted.copy()

            bias_data["Forecast_Direction"] = np.select(
                [
                    bias_data["Bias_Pct"] < 0,
                    bias_data["Bias_Pct"] > 0
                ],
                [
                    "Underforecast",
                    "Overforecast"
                ],
                default="Unbiased"
            )

            bias_fig = px.bar(
                bias_data,
                x="Bias_Pct",
                y="Model",
                orientation="h",
                color="Forecast_Direction",
                color_discrete_map={
                    "Underforecast": "#dc2626",
                    "Overforecast": "#f59e0b",
                    "Unbiased": "#16a34a"
                },
                labels={
                    "Bias_Pct": "Forecast Bias (%)"
                }
            )

            bias_fig.add_vline(
                x=0,
                line_dash="dash",
                line_color="gray"
            )

            bias_fig.update_layout(height=350)

            st.plotly_chart(
                bias_fig,
                width="stretch",
                key=f"{chart_key}_bias"
            )

            st.caption(
                "Negative bias indicates underforecasting. "
                "Positive bias indicates overforecasting."
            )

    # Daily forecast evaluation
    with daily_tab:

        display_model_performance(
            daily_validation_metrics,
            daily_test_metrics,
            "daily"
        )

        st.warning(
            "Although tuned XGBoost achieved the lowest "
            "daily test WAPE among the evaluated test models, "
            "its substantial underforecasting bias limits "
            "its suitability for replenishment planning."
        )

    # Seven-day forecast evaluation
    with lead_tab:

        display_model_performance(
            lead_validation_metrics,
            lead_test_metrics,
            "lead"
        )

        st.success(
            "The Four-Week Average was selected for inventory "
            "planning based on validation performance and "
            "the balance between forecasting error and "
            "product-level volume error."
        )

    # Explain evaluation methodology
    with methodology_tab:

        st.subheader("Time-Based Data Splitting")

        split_summary = pd.DataFrame({
            "Dataset": [
                "Training",
                "Validation",
                "Testing"
            ],
            "Start Date": [
                "2010-12-01",
                "2011-10-14",
                "2011-11-11"
            ],
            "End Date": [
                "2011-10-13",
                "2011-11-10",
                "2011-12-08"
            ]
        })

        st.dataframe(
            split_summary,
            hide_index=True,
            width="stretch"
        )

        st.caption(
            "The first 28 training days were used as "
            "historical context for lag and rolling features."
        )

        st.subheader("Evaluation Metrics")

        st.markdown("""
        - **MAE:** Mean absolute forecasting error in units.
        - **RMSE:** Root mean squared error, which penalizes
          large forecasting errors.
        - **WAPE:** Total absolute error divided by total
          actual demand, expressed as a percentage.
        - **Forecast Bias:** Measures systematic overforecasting
          or underforecasting.
        - **Product Volume Error:** Measures errors in cumulative
          forecast quantities across products.
        """)

        st.subheader("Model Selection Strategy")

        st.markdown("""
        - Chronological training, validation, and testing.
        - Historical lag and rolling features.
        - Date-based cross-validation.
        - XGBoost hyperparameter optimization.
        - Comparison against traditional forecasting baselines.
        - Model selection based on validation results.
        - Final evaluation using the held-out test period.
        """)

        st.subheader("Project Limitations")

        st.markdown("""
        - Recorded sales are a proxy for actual demand.
        - Historical demand contains large order spikes.
        - Only ten selected products were forecast.
        - Inventory quantities are simulated.
        - The inventory policy has not been independently
          validated against real warehouse operations.
        """)

else:

    st.header(page)

    st.info("This dashboard module is under development.")