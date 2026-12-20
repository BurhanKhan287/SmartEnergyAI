
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

from dashboard.services.api import get_data


def show():

    st.title("Energy Reports")

    st.markdown(
        "Review your electricity consumption and download usage reports."
    )

    st.divider()

    # Fetch historical data
    summary = get_data("summary/")

    if not summary:
        st.warning("Backend summary data is unavailable.")
        return

    total_readings = summary["total_readings"]

    records = []

    for offset in range(0, total_readings, 5000):

        batch = get_data(
            "history/",
            params={
                "limit": min(5000, total_readings - offset),
                "offset": offset
            }
        )

        if batch is None:
            st.error("Unable to retrieve complete historical data.")
            return

        records.extend(batch)

    if not records:
        st.warning("No historical records are available.")
        return

    # Prepare dataset
    df = pd.DataFrame(records)

    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["date"] = df["timestamp"].dt.date

    df = df.sort_values("timestamp")

    latest_date = df["date"].max()

    # Report period
    report_period = st.selectbox(
        "Select Report Period",
        ["Last 7 Days", "Last 30 Days", "Last 12 Months"]
    )

    if report_period == "Last 7 Days":

        start_date = latest_date - pd.Timedelta(days=6)

        filtered_df = df[
            df["date"] >= start_date
        ].copy()

        grouped_df = (
            filtered_df.groupby("date")["usage_kw"]
            .sum()
            .reset_index()
        )

        grouped_df["Period"] = pd.to_datetime(
            grouped_df["date"]
        ).dt.strftime("%d %b")

        average_label = "Average Daily Consumption"

    elif report_period == "Last 30 Days":

        start_date = latest_date - pd.Timedelta(days=29)

        filtered_df = df[
            df["date"] >= start_date
        ].copy()

        grouped_df = (
            filtered_df.groupby("date")["usage_kw"]
            .sum()
            .reset_index()
        )

        grouped_df["Period"] = pd.to_datetime(
            grouped_df["date"]
        ).dt.strftime("%d %b")

        average_label = "Average Daily Consumption"

    else:

        latest_timestamp = df["timestamp"].max()

        start_month = (
            latest_timestamp.to_period("M") - 11
        )

        filtered_df = df[
            df["timestamp"] >= start_month.start_time
        ].copy()

        filtered_df["month"] = (
            filtered_df["timestamp"].dt.to_period("M")
        )

        grouped_df = (
            filtered_df.groupby("month")["usage_kw"]
            .sum()
            .reset_index()
        )

        grouped_df["Period"] = (
            grouped_df["month"].dt.strftime("%b %Y")
        )

        average_label = "Average Monthly Consumption"

    # Calculate statistics
    usage = grouped_df["usage_kw"].tolist()
    periods = grouped_df["Period"].tolist()

    total_usage = sum(usage)

    average_usage = (
        total_usage / len(usage) if usage else 0
    )

    peak_usage = max(usage) if usage else 0

    st.subheader("Report Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Consumption",
            f"{total_usage:.2f} kWh"
        )

    with col2:
        st.metric(
            average_label,
            f"{average_usage:.2f} kWh"
        )

    with col3:
        st.metric(
            "Peak Period Consumption",
            f"{peak_usage:.2f} kWh"
        )

    st.divider()

    # Consumption chart
    st.subheader("Consumption Overview")

    fig, ax = plt.subplots(figsize=(12, 4))

    ax.bar(
        periods,
        usage,
        color="#FACC15"
    )

    ax.set_ylabel("Consumption (kWh)")
    ax.set_xlabel("Period")
    ax.grid(axis="y", alpha=0.15)

    plt.xticks(rotation=45, ha="right")

    fig.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.divider()

    # Detailed report
    st.subheader("Detailed Report")

    report_df = grouped_df[
        ["Period", "usage_kw"]
    ].copy()

    report_df.columns = [
        "Period",
        "Consumption (kWh)"
    ]

    report_df["Consumption (kWh)"] = (
        report_df["Consumption (kWh)"].round(3)
    )

    st.dataframe(
        report_df,
        use_container_width=True,
        hide_index=True
    )

    # Download report
    csv_data = report_df.to_csv(index=False)

    st.download_button(
        label="Download CSV Report",
        data=csv_data,
        file_name="wattwise_energy_report.csv",
        mime="text/csv"
    )

    st.caption(
        "Report generated using historical household consumption "
        "records from the backend dataset. Values represent "
        "historical consumption, not live readings."
    )
