import streamlit as st
import numpy as np
import matplotlib.pyplot as plt


def show():
        st.title("Anomaly Detection")

        st.markdown(
            '<p class="welcome-subtitle">'
            'Identify unusual electricity consumption patterns '
            'and monitor potential energy wastage.'
            '</p>',
            unsafe_allow_html=True
        )

        st.divider()

        st.caption(
            "⚠️ Demonstration data — anomaly detection model "
            "is not connected yet."
        )

        # KPI Cards

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Anomalies", "08")

        with col2:
            st.metric("High Severity", "02")

        with col3:
            st.metric("Medium Severity", "03")

        with col4:
            st.metric("Low Severity", "03")

        st.write("")
        st.divider()

        # Anomaly Consumption Chart

        st.subheader("📈 Consumption Anomaly Overview")

        hours = np.arange(24)

        normal_usage = np.array([
            8, 7, 7, 6, 6, 7, 8, 9,
            10, 11, 12, 12, 13, 12, 13, 12,
            11, 12, 13, 12, 11, 10, 9, 8
        ])

        actual_usage = normal_usage.copy()

        actual_usage[7] = 16
        actual_usage[14] = 20
        actual_usage[18] = 18

        fig, ax = plt.subplots(figsize=(12, 4))

        ax.plot(
            hours,
            normal_usage,
            color="#A3A3A3",
            linestyle="--",
            linewidth=2,
            label="Expected Usage"
        )

        ax.plot(
            hours,
            actual_usage,
            color="#EAB308",
            linewidth=2.5,
            marker="o",
            markersize=4,
            label="Actual Usage"
        )

        ax.scatter(
            [7, 14, 18],
            [16, 20, 18],
            color="#DC2626",
            s=90,
            zorder=5,
            label="Detected Anomalies"
        )

        ax.set_xlabel("Hour of Day")
        ax.set_ylabel("Consumption (kWh)")
        ax.set_xticks(range(0, 24, 2))
        ax.grid(alpha=0.15)
        ax.legend(frameon=False)

        fig.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

        st.divider()

        # Anomaly Event History

        st.subheader("🚨 Detected Anomaly Events")

        anomaly_data = [
            {
                "Time": "03:15 PM",
                "Consumption": "20.0 kWh",
                "Expected": "13.0 kWh",
                "Severity": "High",
                "Status": "Under Review"
            },
            {
                "Time": "07:20 PM",
                "Consumption": "18.0 kWh",
                "Expected": "13.0 kWh",
                "Severity": "High",
                "Status": "Unresolved"
            },
            {
                "Time": "07:00 AM",
                "Consumption": "16.0 kWh",
                "Expected": "9.0 kWh",
                "Severity": "Medium",
                "Status": "Resolved"
            },
            {
                "Time": "11:30 AM",
                "Consumption": "15.0 kWh",
                "Expected": "12.0 kWh",
                "Severity": "Low",
                "Status": "Resolved"
            }
        ]

        st.dataframe(
            anomaly_data,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # Anomaly Insights

        st.subheader("💡 Anomaly Insights")

        left, right = st.columns(2)

        with left:

            st.info(
                "**Possible Energy Waste**\n\n"
                "Unusual consumption during periods of "
                "normally low electricity demand."
            )

        with right:

            st.warning(
                "**Recommended Action**\n\n"
                "Review appliances operating during unusual "
                "consumption periods."
            )
