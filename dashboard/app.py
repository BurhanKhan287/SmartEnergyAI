
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="WattWise | Smart Energy",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #FFFFFF;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #EEEEEE;
}

.brand-title {
    font-size: 25px;
    font-weight: 800;
    color: #222222;
    text-align: center;
    padding-top: 10px;
}

.brand-icon {
    color: #EAB308;
    font-size: 35px;
}

.brand-subtitle {
    color: #777777;
    font-size: 12px;
    text-align: center;
    font-weight: 600;
    letter-spacing: 1px;
}

[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 8px;
}

[data-testid="stSidebar"] div[role="radiogroup"] label {
    background-color: #FFFFFF;
    padding: 10px 12px;
    border-radius: 9px;
    border: 1px solid transparent;
    transition: 0.2s;
}

[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
    background-color: #FACC15;
    color: #222222;
    font-weight: 700;
}

[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child {
    display: none;
}

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #EEEEEE;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0px 3px 10px rgba(0,0,0,0.05);
}

[data-testid="stMetricLabel"] {
    color: #555555;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #222222;
    font-weight: 800;
}

h1, h2, h3 {
    color: #222222;
}

hr {
    border-color: #EEEEEE;
}

.status-online {
    color: #16A34A;
    font-weight: 700;
    text-align: right;
    padding-top: 12px;
}

.welcome-subtitle {
    color: #777777;
    font-size: 15px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
        <div class="brand-title">
            <span class="brand-icon">⚡</span><br>
            WattWise
        </div>

        <div class="brand-subtitle">
            SMART ENERGY INTELLIGENCE
        </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.divider()

    st.caption("NAVIGATION")

    selected_page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Forecasting",
            "Anomaly Detection",
            "Historical Data",
            "Reports",
            "Alerts",
            "Settings"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.write("⚡ **AI-Powered Energy Monitoring**")

    st.caption("Version 1.0.0")


# ==========================================
# 4. DASHBOARD PAGE
# ==========================================

if selected_page == "Dashboard":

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


# ==========================================
# 5. FORECASTING PAGE
# ==========================================

elif selected_page == "Forecasting":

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


# ==========================================
# 6. ANOMALY DETECTION PAGE
# ==========================================

elif selected_page == "Anomaly Detection":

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



elif selected_page == "Historical Data":

    st.title("Historical Energy Data")

    st.markdown(
        '<p class="welcome-subtitle">'
        'Explore previous electricity consumption and usage patterns.'
        '</p>',
        unsafe_allow_html=True
    )

    st.divider()

    st.caption("⚠️ Demonstration data — historical dataset integration is pending.")

    # Time period filter

    period = st.selectbox(
        "Select Time Period",
        ["Last 7 Days", "Last 30 Days", "Last 12 Months"]
    )

    if period == "Last 7 Days":

        dates = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

        usage = [42, 38, 45, 51, 47, 56, 48]

    elif period == "Last 30 Days":

        dates = [f"Day {i}" for i in range(1, 31)]

        usage = [
            42, 38, 45, 51, 47, 56, 48, 44, 52, 49,
            46, 55, 58, 43, 47, 51, 54, 48, 42, 50,
            57, 53, 46, 49, 55, 52, 48, 44, 51, 56
        ]

    else:

        dates = [
            "Jan", "Feb", "Mar", "Apr", "May", "Jun",
            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
        ]

        usage = [980, 920, 1050, 1100, 1250, 1380,
                 1450, 1420, 1300, 1180, 1020, 960]

    # Calculate statistics

    total_usage = sum(usage)

    average_usage = total_usage / len(usage)

    highest_usage = max(usage)

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Consumption",
            f"{total_usage:.1f} kWh"
        )

    with col2:
        st.metric(
            "Average Usage",
            f"{average_usage:.1f} kWh"
        )

    with col3:
        st.metric(
            "Highest Usage",
            f"{highest_usage:.1f} kWh"
        )

    st.divider()

    # Historical chart

    st.subheader("📈 Historical Consumption Trend")

    fig, ax = plt.subplots(figsize=(12, 4))

    ax.plot(
        dates,
        usage,
        color="#EAB308",
        linewidth=2.5,
        marker="o",
        markersize=4
    )

    ax.fill_between(
        range(len(usage)),
        usage,
        color="#FACC15",
        alpha=0.15
    )

    ax.set_ylabel("Consumption (kWh)")
    ax.grid(alpha=0.15)

    if period == "Last 30 Days":
        ax.set_xticks(range(0, 30, 2))

    fig.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.divider()

    # Historical data table

    st.subheader("📋 Consumption Records")

    historical_table = []

    for date, value in zip(dates, usage):

        historical_table.append({
            "Period": date,
            "Consumption (kWh)": value
        })

    st.dataframe(
        historical_table,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Insights

    st.subheader("💡 Historical Insights")

    if highest_usage > average_usage * 1.15:

        st.warning(
            "Your highest consumption period was noticeably "
            "above the average. Review usage during that period."
        )

    else:

        st.success(
            "Your consumption has remained relatively consistent "
            "during this selected period."
        )

elif selected_page == "Reports":
    st.title("Energy Reports")
    st.markdown(
        "Review your electricity consumption and download usage reports."
    )

    st.divider()

    # Report period
    report_period = st.selectbox(
        "Select Report Period",
        ["Last 7 Days", "Last 30 Days", "Last 12 Months"]
    )

    # Dummy report data
    if report_period == "Last 7 Days":
        periods = ["Monday", "Tuesday", "Wednesday",
                   "Thursday", "Friday", "Saturday", "Sunday"]
        usage = [42, 38, 45, 51, 47, 56, 48]

    elif report_period == "Last 30 Days":
        periods = [f"Day {i}" for i in range(1, 31)]
        usage = [
            30, 32, 28, 35, 40, 38, 42, 36, 33, 39,
            44, 41, 37, 35, 43, 46, 40, 38, 42, 45,
            48, 44, 39, 41, 47, 50, 46, 43, 49, 52
        ]

    else:
        periods = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                   "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        usage = [850, 920, 880, 950, 1020, 980,
                 1100, 1150, 1080, 990, 940, 1050]

    # Calculate report statistics
    total_usage = sum(usage)
    average_usage = total_usage / len(usage)
    peak_usage = max(usage)

    st.subheader("Report Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Consumption", f"{total_usage:.1f} kWh")

    with col2:
        st.metric("Average Consumption", f"{average_usage:.1f} kWh")

    with col3:
        st.metric("Peak Consumption", f"{peak_usage:.1f} kWh")

    st.divider()

    # Consumption chart
    st.subheader("Consumption Overview")

    fig, ax = plt.subplots(figsize=(12, 4))

    ax.bar(periods, usage, color="#FACC15")
    ax.set_ylabel("Consumption (kWh)")
    ax.set_xlabel("Period")
    ax.grid(axis="y", alpha=0.15)

    plt.xticks(rotation=45)
    fig.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.divider()

    # Detailed report
    st.subheader("Detailed Report")

    report_df = pd.DataFrame({
        "Period": periods,
        "Consumption (kWh)": usage
    })

    st.dataframe(report_df, use_container_width=True)

    # Download report
    csv_data = report_df.to_csv(index=False)

    st.download_button(
        label="Download CSV Report",
        data=csv_data,
        file_name="wattwise_energy_report.csv",
        mime="text/csv"
    )

    st.caption(
        "Note: This report currently uses demonstration data. "
        "Real consumption data will be connected later."
    )

elif selected_page == "Alerts":
    st.title("Energy Alerts")
    st.markdown(
        "Monitor unusual consumption and important energy notifications."
    )

    st.divider()

    # Dummy alert statistics
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Alerts", "12")

    with col2:
        st.metric("Critical Alerts", "2", delta="-1")

    with col3:
        st.metric("Resolved Alerts", "8")

    st.divider()

    st.subheader("Recent Notifications")

    alerts = [
        {
            "Time": "Today, 10:45 AM",
            "Alert": "Unusual Energy Consumption",
            "Description": "Consumption exceeded the normal usage range.",
            "Severity": "High",
            "Status": "Active"
        },
        {
            "Time": "Today, 09:20 AM",
            "Alert": "High Power Usage",
            "Description": "Electricity usage increased above the expected level.",
            "Severity": "Medium",
            "Status": "Active"
        },
        {
            "Time": "Yesterday, 08:15 PM",
            "Alert": "Consumption Returned to Normal",
            "Description": "Power consumption returned to its usual range.",
            "Severity": "Low",
            "Status": "Resolved"
        },
        {
            "Time": "Yesterday, 02:30 PM",
            "Alert": "Possible Energy Waste",
            "Description": "Energy usage remained unusually high during low activity.",
            "Severity": "Medium",
            "Status": "Resolved"
        },
        {
            "Time": "Yesterday, 11:10 AM",
            "Alert": "Forecast Warning",
            "Description": "Expected consumption may be higher tomorrow.",
            "Severity": "High",
            "Status": "Active"
        }
    ]

    for alert in alerts:
        with st.container(border=True):
            col1, col2 = st.columns([4, 1])

            with col1:
                st.markdown(f"**{alert['Alert']}**")
                st.caption(alert["Time"])
                st.write(alert["Description"])

            with col2:
                if alert["Severity"] == "High":
                    st.error("High")
                elif alert["Severity"] == "Medium":
                    st.warning("Medium")
                else:
                    st.success("Low")

                st.caption(f"Status: {alert['Status']}")

    st.divider()

    # Alert insights
    st.subheader("AI Alert Insights")

    st.info(
        "Your recent usage shows a few unusual consumption patterns. "
        "Review high-severity alerts to identify possible energy waste."
    )

    st.caption(
        "Note: These are demonstration alerts. "
        "Real anomaly notifications will be connected to the ML model later."
    )

elif selected_page == "Settings":
    st.title("Settings")
    st.markdown(
        "Manage your WattWise preferences and monitoring configuration."
    )

    st.divider()

    # Profile Settings
    st.subheader("User Profile")

    col1, col2 = st.columns(2)

    with col1:
        username = st.text_input("Username", value="WattWise User")

    with col2:
        email = st.text_input("Email Address", value="user@example.com")

    st.divider()

    # Energy Monitoring Settings
    st.subheader("Energy Monitoring")

    col1, col2 = st.columns(2)

    with col1:
        monitoring_interval = st.selectbox(
            "Monitoring Interval",
            ["5 Minutes", "15 Minutes", "30 Minutes", "1 Hour"]
        )

    with col2:
        energy_limit = st.number_input(
            "Daily Energy Limit (kWh)",
            min_value=1,
            max_value=1000,
            value=50
        )

    st.divider()

    # Notification Settings
    st.subheader("Notification Preferences")

    email_notifications = st.toggle(
        "Email Notifications",
        value=True
    )

    high_alerts = st.toggle(
        "High Severity Alerts",
        value=True
    )

    medium_alerts = st.toggle(
        "Medium Severity Alerts",
        value=True
    )

    st.divider()

    # System Information
    st.subheader("System Information")

    col1, col2 = st.columns(2)

    with col1:
        st.info("Application: WattWise")

    with col2:
        st.info("Environment: Development")

    st.caption("Version 1.0.0 | Smart Energy Intelligence System")

    if st.button("Save Settings", type="primary"):
        st.success("Settings saved for this session!")

else:
    st.title(selected_page)
    st.info("This section is under development.")



