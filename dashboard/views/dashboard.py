import streamlit as st
import numpy as np
import matplotlib.pyplot as plt


def show():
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

        st.caption("⚠️ Demonstration data — backend integration is pending.")

        # KPI Cards

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                label="⚡ Current Consumption",
                value="12.8 kWh",
                delta="2.1%"
            )

        with col2:
            st.metric(
                label="📊 Forecast (Next Hour)",
                value="13.1 kWh",
                delta="2.3%"
            )

        with col3:
            st.metric(
                label="⚠️ Anomaly Status",
                value="Normal",
                delta="No unusual usage",
                delta_color="off"
            )

        with col4:
            st.metric(
                label="🍃 Energy Efficiency",
                value="94.2%",
                delta="1.5%"
            )

        st.write("")

        # Consumption and Forecast Charts

        left, right = st.columns([2, 1])

        hours = np.arange(24)

        actual = np.array([
            10, 9, 8, 7, 6.5, 7, 8, 9,
            11, 13, 14, 13, 14, 14, 15, 14,
            13, 14, 15, 14, 13, 12, 11, 10
        ])

        forecast = np.array([
            10, 9, 8, 7, 6.5, 7, 8, 9,
            10, 11, 12, 13, 13, 13, 14, 14,
            14, 14, 14, 13, 12, 11, 10, 9
        ])

        with left:

            st.subheader("📈 Consumption Trend")

            fig, ax = plt.subplots(figsize=(9, 3.5))

            ax.plot(
                hours,
                actual,
                color="#EAB308",
                linewidth=2.5,
                label="Actual"
            )

            ax.plot(
                hours,
                forecast,
                color="#555555",
                linestyle="--",
                linewidth=2,
                label="Forecast"
            )

            ax.fill_between(
                hours,
                actual,
                color="#FACC15",
                alpha=0.15
            )

            ax.set_xlabel("Hour")
            ax.set_ylabel("Consumption (kWh)")
            ax.set_xticks([0, 4, 8, 12, 16, 20, 23])

            ax.legend(frameon=False)
            ax.grid(alpha=0.15)

            fig.tight_layout()

            st.pyplot(fig)
            plt.close(fig)

        with right:

            st.subheader("⏰ Next 6-Hour Forecast")

            future_hours = [
                "15:00", "16:00", "17:00",
                "18:00", "19:00", "20:00"
            ]

            future_values = [
                13.1, 13.5, 14.0,
                14.6, 14.2, 13.8
            ]

            fig, ax = plt.subplots(figsize=(5, 3.5))

            bars = ax.bar(
                future_hours,
                future_values,
                color="#FACC15",
                width=0.7
            )

            ax.set_ylabel("Consumption (kWh)")
            ax.grid(axis="y", alpha=0.15)

            ax.bar_label(
                bars,
                fmt="%.1f",
                padding=3,
                fontsize=9
            )

            fig.tight_layout()

            st.pyplot(fig)
            plt.close(fig)

        st.write("")

        # Recent Alerts and Energy Insights

        left, right = st.columns([1.5, 1])

        with left:

            st.subheader("🔔 Recent Alerts")

            st.warning(
                "⚠️ Anomaly Detected\n\n"
                "Unexpected consumption spike at 03:15 PM."
            )

            st.info(
                "ℹ️ Daily Report Generated\n\n"
                "Energy report for today is available."
            )

            st.success(
                "✓ System Normal\n\n"
                "All systems operational."
            )

        with right:

            st.subheader("📊 Energy Insights")

            st.metric(
                "Total Usage Today",
                "307.4 kWh"
            )

            st.metric(
                "Forecast Accuracy",
                "96.3%"
            )

            st.metric(
                "Consumption Change",
                "+2.1%",
                delta="vs. yesterday"
            )
