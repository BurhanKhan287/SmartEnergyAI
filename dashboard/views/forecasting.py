import streamlit as st
import numpy as np
import matplotlib.pyplot as plt


def show():
        st.title("Energy Forecasting")

        st.markdown(
            '<p class="welcome-subtitle">'
            'Analyze predicted electricity consumption and upcoming demand.'
            '</p>',
            unsafe_allow_html=True
        )

        st.divider()

        st.caption(
            "⚠️ Demonstration data — ML model integration is pending."
        )

        # Forecast KPIs

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Next Hour Forecast",
                "13.1 kWh",
                delta="0.3 kWh"
            )

        with col2:
            st.metric(
                "Next 24 Hours",
                "298.5 kWh",
                delta="2.1%"
            )

        with col3:
            st.metric(
                "Expected Peak",
                "18:00",
                delta="14.6 kWh",
                delta_color="off"
            )

        st.write("")
        st.divider()

        # 24-Hour Forecast Chart

        st.subheader("📈 Predicted Consumption — Next 24 Hours")

        forecast_hours = np.arange(24)

        forecast_values = np.array([
            9.5, 8.8, 8.2, 7.5, 7.2, 7.8,
            8.5, 9.4, 10.5, 11.8, 12.5, 13.0,
            13.4, 13.8, 14.1, 14.6, 14.2, 13.9,
            13.5, 12.8, 12.1, 11.5, 10.8, 10.0
        ])

        fig, ax = plt.subplots(figsize=(12, 4))

        ax.plot(
            forecast_hours,
            forecast_values,
            color="#EAB308",
            linewidth=2.5,
            marker="o",
            markersize=4,
            label="Predicted Consumption"
        )

        ax.fill_between(
            forecast_hours,
            forecast_values,
            color="#FACC15",
            alpha=0.15
        )

        ax.set_xlabel("Hour of Day")
        ax.set_ylabel("Predicted Consumption (kWh)")
        ax.set_xticks(range(0, 24, 2))
        ax.grid(alpha=0.15)
        ax.legend(frameon=False)

        fig.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

        st.divider()

        # Hourly Forecast Table

        st.subheader("🕒 Hourly Forecast Details")

        forecast_table = []

        for hour in range(24):

            forecast_table.append({
                "Hour": f"{hour:02d}:00",
                "Predicted Usage (kWh)": round(
                    float(forecast_values[hour]), 2
                )
            })

        st.dataframe(
            forecast_table,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # Model Performance

        st.subheader("🤖 Forecast Model Performance")

        st.caption(
            "Illustrative comparison only. Actual model metrics "
            "will be connected after ML integration."
        )

        model1, model2 = st.columns(2)

        with model1:

            st.metric(
                "Linear Regression",
                "92.4%",
                delta="Sample accuracy",
                delta_color="off"
            )

        with model2:

            st.metric(
                "Random Forest",
                "96.3%",
                delta="Sample accuracy",
                delta_color="off"
            )

        st.info(
            "Random Forest currently shows a better illustrative "
            "result. Actual performance will be determined using "
            "MAE, RMSE, and R² after model integration."
        )
