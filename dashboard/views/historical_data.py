
import streamlit as st
import matplotlib.pyplot as plt

from datetime import datetime, timedelta
from dashboard.services.api import get_data


def show():

    st.title("Historical Energy Data")

    st.markdown(
        '<p class="welcome-subtitle">'
        'Explore previous electricity consumption and usage patterns.'
        '</p>',
        unsafe_allow_html=True
    )

    st.divider()

    # Fetch total number of historical readings
    summary = get_data("summary/")

    if not summary:
        st.warning("Historical summary data is unavailable.")
        return

    total_readings = summary["total_readings"]

    # Fetch all historical readings using pagination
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
        st.warning("No historical readings are available.")
        return

    # Convert timestamps and prepare records
    for record in records:
        record["datetime"] = datetime.fromisoformat(
            record["timestamp"]
        )

    records.sort(key=lambda item: item["datetime"])

    latest_date = records[-1]["datetime"].date()

    st.caption(
        f"Historical dataset: {records[0]['datetime'].date()} "
        f"to {latest_date}. These are recorded readings, "
        "not live consumption."
    )

    # Time period filter
    period = st.selectbox(
        "Select Time Period",
        ["Last 7 Days", "Last 30 Days", "Last 12 Months"]
    )

    grouped_usage = {}

    if period == "Last 7 Days":

        start_date = latest_date - timedelta(days=6)

        for record in records:
            date = record["datetime"].date()

            if start_date <= date <= latest_date:
                grouped_usage[date] = (
                    grouped_usage.get(date, 0)
                    + record["usage_kw"]
                )

        dates = [
            (start_date + timedelta(days=i)).strftime("%d %b")
            for i in range(7)
        ]

        values = [
            grouped_usage.get(
                start_date + timedelta(days=i), 0
            )
            for i in range(7)
        ]

    elif period == "Last 30 Days":

        start_date = latest_date - timedelta(days=29)

        for record in records:
            date = record["datetime"].date()

            if start_date <= date <= latest_date:
                grouped_usage[date] = (
                    grouped_usage.get(date, 0)
                    + record["usage_kw"]
                )

        dates = [
            (start_date + timedelta(days=i)).strftime("%d %b")
            for i in range(30)
        ]

        values = [
            grouped_usage.get(
                start_date + timedelta(days=i), 0
            )
            for i in range(30)
        ]

    else:

        # Last 12 calendar months, including latest month
        year = latest_date.year
        month = latest_date.month

        months = []

        for i in range(11, -1, -1):
            month_index = year * 12 + month - 1 - i
            target_year = month_index // 12
            target_month = month_index % 12 + 1

            months.append((target_year, target_month))

        for record in records:
            date = record["datetime"].date()
            key = (date.year, date.month)

            if key in months:
                grouped_usage[key] = (
                    grouped_usage.get(key, 0)
                    + record["usage_kw"]
                )

        dates = [
            datetime(y, m, 1).strftime("%b %Y")
            for y, m in months
        ]

        values = [
            grouped_usage.get(key, 0)
            for key in months
        ]

    # Calculate statistics
    total_usage = sum(values)
    average_usage = total_usage / len(values) if values else 0
    highest_usage = max(values) if values else 0

    average_label = (
        "Average Monthly Consumption"
        if period == "Last 12 Months"
        else "Average Daily Consumption"
    )

    st.write("")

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
            "Highest Period Consumption",
            f"{highest_usage:.2f} kWh"
        )

    st.divider()

    # Historical chart
    st.subheader("Historical Consumption Trend")

    fig, ax = plt.subplots(figsize=(12, 4))

    x_positions = range(len(values))

    ax.plot(
        x_positions,
        values,
        color="#EAB308",
        linewidth=2.5,
        marker="o",
        markersize=4
    )

    ax.fill_between(
        x_positions,
        values,
        color="#FACC15",
        alpha=0.15
    )

    ax.set_ylabel("Consumption (kWh)")
    ax.set_xticks(list(x_positions))
    ax.set_xticklabels(dates, rotation=45, ha="right")
    ax.grid(alpha=0.15)

    if period == "Last 30 Days":
        ax.set_xticks(list(range(0, 30, 2)))
        ax.set_xticklabels(
            [dates[i] for i in range(0, 30, 2)],
            rotation=45,
            ha="right"
        )

    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

    st.divider()

    # Historical data table
    st.subheader("Consumption Records")

    historical_table = [
        {
            "Period": date,
            "Consumption (kWh)": round(value, 3)
        }
        for date, value in zip(dates, values)
    ]

    st.dataframe(
        historical_table,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Historical insights
    st.subheader("Historical Insights")

    if highest_usage > average_usage * 1.15:

        st.warning(
            "Your highest consumption period was noticeably "
            "above the average. Review usage during that period."
        )

    else:

        st.success(
            "Consumption has remained relatively consistent "
            "across the selected periods."
        )
