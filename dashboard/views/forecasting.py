
import streamlit as st
import matplotlib.pyplot as plt

from dashboard.services.api import get_data


def show():

    st.title("Energy Forecasting")

    st.markdown(
        '<p class="welcome-subtitle">'
        'Analyze predicted electricity consumption and upcoming demand.'
        '</p>',
        unsafe_allow_html=True
    )

    st.divider()

    # Fetch actual forecast data
    forecasts = get_data(
        "forecast/",
        params={"limit": 10}
    )

    if not forecasts:
        st.warning("Forecast data is currently unavailable.")
        return

    # Extract predictions
    linear_forecast = next(
        (
            item for item in forecasts
            if item["model_name"] == "Linear Regression"
        ),
        None
    )

    rf_forecast = next(
        (
            item for item in forecasts
            if item["model_name"] == "Random Forest"
        ),
        None
    )

    # Forecast KPIs
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Linear Regression Forecast",
            (
                f"{linear_forecast['predicted_usage_kw']:.3f} kW"
                if linear_forecast else "N/A"
            )
        )

    with col2:
        st.metric(
            "Random Forest Forecast",
            (
                f"{rf_forecast['predicted_usage_kw']:.3f} kW"
                if rf_forecast else "N/A"
            )
        )

    with col3:

        if linear_forecast and rf_forecast:

            average_prediction = (
                linear_forecast["predicted_usage_kw"]
                + rf_forecast["predicted_usage_kw"]
            ) / 2

            st.metric(
                "Average Model Prediction",
                f"{average_prediction:.3f} kW"
            )

        else:
            st.metric(
                "Average Model Prediction",
                "N/A"
            )

    st.write("")
    st.divider()

    # Forecast Comparison Chart
    st.subheader("Predicted Consumption by Model")

    if linear_forecast and rf_forecast:

        model_names = [
            "Linear Regression",
            "Random Forest"
        ]

        predicted_values = [
            linear_forecast["predicted_usage_kw"],
            rf_forecast["predicted_usage_kw"]
        ]

        fig, ax = plt.subplots(figsize=(12, 4))

        bars = ax.bar(
            model_names,
            predicted_values,
            color=["#EAB308", "#555555"],
            width=0.5
        )

        ax.set_ylabel("Predicted Consumption (kW)")
        ax.grid(axis="y", alpha=0.15)

        ax.bar_label(
            bars,
            fmt="%.3f kW",
            padding=4
        )

        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    else:
        st.warning(
            "Both model predictions are required "
            "to display the comparison chart."
        )

    st.divider()

    # Forecast Details
    st.subheader("Forecast Details")

    forecast_table = []

    for item in forecasts:

        forecast_table.append({
            "Forecast Timestamp": item["timestamp"],
            "Model": item["model_name"],
            "Predicted Usage (kW)": round(
                item["predicted_usage_kw"], 3
            )
        })

    st.dataframe(
        forecast_table,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Model Performance
    st.subheader("Forecast Model Performance")

    st.caption(
        "Evaluation results from the trained models' "
        "chronological test dataset."
    )

    performance_data = [
        {
            "Model": "Linear Regression",
            "MAE": 0.5795,
            "RMSE": 0.7499,
            "R²": 0.4060
        },
        {
            "Model": "Random Forest",
            "MAE": 0.5625,
            "RMSE": 0.7172,
            "R²": 0.4567
        }
    ]

    st.dataframe(
        performance_data,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "Lower MAE and RMSE indicate smaller prediction errors. "
        "Higher R² indicates better explanatory performance. "
        "Random Forest performed better on these test metrics."
    )

    st.caption(
        "Note: Forecasts currently represent the next hour "
        "relative to the historical dataset, not live household demand."
    )
