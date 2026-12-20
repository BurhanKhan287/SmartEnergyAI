
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

from dashboard.services.api import get_data


def show():

    # Fetch backend data
    summary = get_data("summary/")
    history_data = get_data(
    "history/",
    params={
        "limit": 24,
        "offset": max(0, summary["total_readings"] - 24)
    }
) if summary else None

    forecasts = get_data("forecast/")

    latest_reading = get_data(
        "history/",
        params={"limit": 1, "offset": 8705}
    )

    anomalies = get_data(
    "anomalies/",
    params={
        "limit": 10,
        "offset": max(0, summary["total_readings"] - 10)
    }
) if summary else None

    # Header
    header_left, header_right = st.columns([3, 1])

    with header_left:

        st.title("Welcome to WattWise")

        st.markdown(
            '<p class="welcome-subtitle">'
            'Monitor, forecast, and optimize your energy consumption.'
            '</p>',
            unsafe_allow_html=True
        )

    with header_right:

        st.markdown(
            '<div class="status-online">● System Online</div>',
            unsafe_allow_html=True
        )

        time_range = st.selectbox(
            "Time Range",
            ["1 Day", "1 Week", "1 Month", "3 Months", "1 Year"]
        )

    st.divider()

    # KPI Cards - Real Backend Data

    current_usage = (
        latest_reading[0]["usage_kw"]
        if latest_reading else None
    )

    linear_forecast = next(
        (
            f["predicted_usage_kw"]
            for f in (forecasts or [])
            if f["model_name"] == "Linear Regression"
        ),
        None
    )

    rf_forecast = next(
        (
            f["predicted_usage_kw"]
            for f in (forecasts or [])
            if f["model_name"] == "Random Forest"
        ),
        None
    )

    anomaly_status = (
        anomalies[0]["status"]
        if anomalies else "Unavailable"
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Latest Historical Consumption",
            value=(
                f"{current_usage:.3f} kW"
                if current_usage is not None else "N/A"
            )
        )

    with col2:
        st.metric(
            label="Linear Regression Forecast",
            value=(
                f"{linear_forecast:.3f} kW"
                if linear_forecast is not None else "N/A"
            )
        )

    with col3:
        st.metric(
            label="Random Forest Forecast",
            value=(
                f"{rf_forecast:.3f} kW"
                if rf_forecast is not None else "N/A"
            )
        )

    with col4:
        st.metric(
            label="Latest Anomaly Status",
            value=anomaly_status
        )

    st.write("")

    # Consumption and Forecast Charts

    left, right = st.columns([2, 1])

    # Actual historical consumption from backend

    if history_data:
        hours = [
            reading["timestamp"][11:16]
            for reading in history_data
        ]

        actual = [
            reading["usage_kw"]
            for reading in history_data
        ]
    else:
        hours = []
        actual = []

   
    with left:

        st.subheader("📈 Consumption Trend")

        if history_data:

            fig, ax = plt.subplots(figsize=(9, 3.5))

            ax.plot(
                hours,
                actual,
                color="#EAB308",
                linewidth=2.5,
                marker="o",
                markersize=3,
                label="Actual Consumption"
            )

            ax.fill_between(
                range(len(actual)),
                actual,
                color="#FACC15",
                alpha=0.15
            )

            ax.set_xlabel("Time")
            ax.set_ylabel("Consumption (kW)")
            ax.tick_params(axis="x", rotation=45)
            ax.legend(frameon=False)
            ax.grid(alpha=0.15)

            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

        else:
            st.warning("Historical consumption data is unavailable.")
    
    with right:

        st.subheader("Model Forecast Comparison")

        if forecasts:

            model_names = [
                forecast["model_name"]
                for forecast in forecasts
            ]

            predicted_values = [
                forecast["predicted_usage_kw"]
                for forecast in forecasts
            ]

            fig, ax = plt.subplots(figsize=(5, 3.5))

            bars = ax.bar(
                model_names,
                predicted_values,
                color=["#EAB308", "#555555"],
                width=0.6
            )

            ax.set_ylabel("Predicted Consumption (kW)")
            ax.grid(axis="y", alpha=0.15)

            ax.bar_label(
                bars,
                fmt="%.3f",
                padding=3,
                fontsize=9
            )

            ax.tick_params(axis="x", rotation=15)

            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

        else:
            st.warning("Forecast data is unavailable.")

    # Recent Alerts and Energy Insights

    left, right = st.columns([1.5, 1])

    
    with left:

        st.subheader("Recent Alerts")

        if anomalies:

            detected_anomalies = [
                item for item in anomalies
                if item["status"].lower() == "anomaly"
            ]

            if detected_anomalies:

                for item in detected_anomalies:

                    st.warning(
                        f"Anomaly detected at "
                        f"{item['timestamp']}\n\n"
                        f"Consumption: "
                        f"{item['actual_usage_kw']:.3f} kW"
                    )

            else:

                st.success(
                    "No anomalies detected in the latest "
                    "10 historical readings."
                )

        else:
            st.info("Anomaly data is unavailable.")

    with right:

        st.subheader("📊 Energy Insights")

        if summary:

            st.metric(
                "Average Usage",
                f"{summary['average_usage_kw']:.3f} kW"
            )

            st.metric(
                "Peak Usage",
                f"{summary['peak_usage_kw']:.3f} kW"
            )

            st.metric(
                "Total Historical Readings",
                f"{summary['total_readings']:,}"
            )
