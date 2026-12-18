import streamlit as st
from dashboard.components.styles import apply_styles
from dashboard.components.sidebar import show_sidebar
from dashboard.views import dashboard, forecasting, anomaly_detection, historical_data, reports, alerts, settings


st.set_page_config(
    page_title="WattWise | Smart Energy",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_styles()
selected_page = show_sidebar()

page_functions = {
    "Dashboard": dashboard.show,
    "Forecasting": forecasting.show,
    "Anomaly Detection": anomaly_detection.show,
    "Historical Data": historical_data.show,
    "Reports": reports.show,
    "Alerts": alerts.show,
    "Settings": settings.show,
}

page_functions[selected_page]()
