import numpy as np
import matplotlib.pyplot as plt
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

/* Main background */
.stApp {
    background-color: #FFFFFF;
}

/* Remove unnecessary top spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #EEEEEE;
}

/* Sidebar branding */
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

/* Sidebar navigation */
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

/* Hide radio circles */
[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child {
    display: none;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #EEEEEE;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0px 3px 10px rgba(0,0,0,0.05);
}

/* Metric labels */
[data-testid="stMetricLabel"] {
    color: #555555;
    font-weight: 600;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #222222;
    font-weight: 800;
}

/* Headings */
h1, h2, h3 {
    color: #222222;
}

/* Dividers */
hr {
    border-color: #EEEEEE;
}

/* System status */
.status-online {
    color: #16A34A;
    font-weight: 700;
    text-align: right;
    padding-top: 12px;
}

/* Welcome subtitle */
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
# 4. DASHBOARD HEADER
# ==========================================

if selected_page == "Dashboard":

    header_left, header_right = st.columns([3, 1])

    with header_left:

        st.title("Welcome back, Burhan!")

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


    # ======================================
    # 5. KPI CARDS
    # ======================================

    st.write("")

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

# ======================================
    # 6. CONSUMPTION AND FORECAST CHARTS
    # ======================================

    st.write("")

    left, right = st.columns([2, 1])

    # Generate sample consumption data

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

    # CONSUMPTION TREND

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

    # NEXT SIX-HOUR FORECAST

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


    # ======================================
    # 7. ALERTS AND ENERGY INSIGHTS
    # ======================================

    st.write("")

    left, right = st.columns([1.5, 1])

    # RECENT ALERTS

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

    # ENERGY INSIGHTS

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
# 6. OTHER PAGES
# ==========================================

else:

    st.title(selected_page)

    st.info(
        f"The {selected_page} section is under development."
    )




    