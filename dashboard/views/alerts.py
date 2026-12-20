
import streamlit as st
import pandas as pd

from dashboard.services.api import get_data


def show():

    st.title("Energy Alerts")

    st.markdown(
        "Monitor unusual consumption and important energy notifications."
    )

    st.divider()

    # Fetch summary
    summary = get_data("summary/")

    if not summary:
        st.warning("Backend summary data is unavailable.")
        return

    total_readings = summary["total_readings"]

    # Fetch anomaly records using pagination
    records = []

    for offset in range(0, total_readings, 5000):

        batch = get_data(
            "anomalies/",
            params={
                "limit": min(5000, total_readings - offset),
                "offset": offset
            }
        )

        if batch is None:
            st.error("Unable to retrieve anomaly records.")
            return

        records.extend(batch)

    if not records:
        st.info("No anomaly records are available.")
        return

    # Separate anomaly and normal readings
    anomalies = [
        item for item in records
        if item["status"].lower() == "anomaly"
    ]

    normal_readings = [
        item for item in records
        if item["status"].lower() == "normal"
    ]

    total_alerts = len(anomalies)

    # Alert statistics
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Alerts",
            f"{total_alerts:,}"
        )

    with col2:
        st.metric(
            "Normal Readings",
            f"{len(normal_readings):,}"
        )

    with col3:
        st.metric(
            "Anomaly Rate",
            f"{total_alerts / len(records) * 100:.2f}%"
        )

    st.divider()

    # Recent notifications
    st.subheader("Recent Notifications")

    if anomalies:

        recent_anomalies = sorted(
            anomalies,
            key=lambda item: item["timestamp"],
            reverse=True
        )[:50]

        for alert in recent_anomalies:

            timestamp = pd.to_datetime(
                alert["timestamp"]
            ).strftime("%d %b %Y, %I:%M %p")

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:

                    st.markdown("**Unusual Energy Consumption**")

                    st.caption(timestamp)

                    st.write(
                        f"Recorded consumption: "
                        f"{alert['actual_usage_kw']:.3f} kW"
                    )

                    st.caption(
                        f"Anomaly score: "
                        f"{alert['anomaly_score']:.5f}"
                    )

                with col2:
                    st.error("Anomaly")

    else:

        st.success("No unusual consumption patterns detected.")

    st.divider()

    # Alert insights
    st.subheader("AI Alert Insights")

    anomaly_rate = total_alerts / len(records) * 100

    st.info(
        f"The Isolation Forest model identified "
        f"{total_alerts:,} unusual readings out of "
        f"{len(records):,} historical readings "
        f"({anomaly_rate:.2f}%)."
    )

    st.caption(
        "These notifications represent historical anomaly detections. "
        "Severity classifications and alert resolution tracking "
        "are not currently implemented."
    )
