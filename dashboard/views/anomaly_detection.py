
import streamlit as st
import matplotlib.pyplot as plt

from dashboard.services.api import get_data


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

    # Fetch summary
    summary = get_data("summary/")

    if not summary:
        st.warning("Backend summary data is unavailable.")
        return

    total_readings = summary["total_readings"]

    # Fetch all anomaly records using pagination
    anomalies = []

    for offset in range(0, total_readings, 5000):

        batch = get_data(
            "anomalies/",
            params={
                "limit": min(5000, total_readings - offset),
                "offset": offset
            }
        )

        if batch is None:
            st.error("Unable to retrieve complete anomaly data.")
            return

        anomalies.extend(batch)

    if not anomalies:
        st.warning("No anomaly records are available.")
        return

    # Separate normal readings and anomalies
    detected_anomalies = [
        item for item in anomalies
        if item["status"].lower() == "anomaly"
    ]

    normal_readings = [
        item for item in anomalies
        if item["status"].lower() == "normal"
    ]

    total_anomalies = len(detected_anomalies)
    total_normal = len(normal_readings)

    anomaly_rate = (
        total_anomalies / len(anomalies) * 100
        if anomalies else 0
    )

    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Anomalies",
            f"{total_anomalies:,}"
        )

    with col2:
        st.metric(
            "Normal Readings",
            f"{total_normal:,}"
        )

    with col3:
        st.metric(
            "Anomaly Rate",
            f"{anomaly_rate:.2f}%"
        )

    with col4:
        st.metric(
            "Total Readings",
            f"{len(anomalies):,}"
        )

    st.write("")
    st.divider()

    # Latest 24 readings for chart
    latest_records = anomalies[-24:]

    st.subheader("Consumption Anomaly Overview")

    timestamps = [
        item["timestamp"][11:16]
        for item in latest_records
    ]

    actual_usage = [
        item["actual_usage_kw"]
        for item in latest_records
    ]

    anomaly_positions = [
        index
        for index, item in enumerate(latest_records)
        if item["status"].lower() == "anomaly"
    ]

    if latest_records:

        fig, ax = plt.subplots(figsize=(12, 4))

        ax.plot(
            range(len(actual_usage)),
            actual_usage,
            color="#EAB308",
            linewidth=2.5,
            marker="o",
            markersize=4,
            label="Actual Usage"
        )

        if anomaly_positions:

            ax.scatter(
                anomaly_positions,
                [actual_usage[i] for i in anomaly_positions],
                color="#DC2626",
                s=90,
                zorder=5,
                label="Detected Anomalies"
            )

        ax.set_xlabel("Time")
        ax.set_ylabel("Consumption (kW)")
        ax.set_xticks(range(len(timestamps)))
        ax.set_xticklabels(timestamps, rotation=45)
        ax.grid(alpha=0.15)
        ax.legend(frameon=False)

        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    else:
        st.info("No historical readings available for the chart.")

    st.divider()

    # Anomaly Event History
    st.subheader("Detected Anomaly Events")

    if detected_anomalies:

        anomaly_data = [
            {
                "Timestamp": item["timestamp"],
                "Actual Usage (kW)": round(
                    item["actual_usage_kw"], 3
                ),
                "Anomaly Score": round(
                    item["anomaly_score"], 5
                ),
                "Status": item["status"]
            }
            for item in reversed(detected_anomalies[-100:])
        ]

        st.dataframe(
            anomaly_data,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Showing the latest 100 detected anomalies, "
            "or fewer if less than 100 exist."
        )

    else:
        st.success("No anomalies were detected.")

    st.divider()

    # Anomaly Insights
    st.subheader("Anomaly Insights")

    left, right = st.columns(2)

    with left:

        st.info(
            "**Detection Summary**\n\n"
            f"The Isolation Forest model identified "
            f"{total_anomalies:,} unusual readings out of "
            f"{len(anomalies):,} total readings."
        )

    with right:

        st.warning(
            "**Understanding Anomaly Scores**\n\n"
            "Lower decision-function scores indicate "
            "more unusual observations. These scores are "
            "not probabilities or severity percentages."
        )
