
import streamlit as st

from dashboard.services.api import get_data


def show():

    st.title("Settings")

    st.markdown(
        "Manage your WattWise preferences and monitoring configuration."
    )

    st.divider()

    # Profile Settings
    st.subheader("User Profile")

    col1, col2 = st.columns(2)

    with col1:
        username = st.text_input(
            "Username",
            value=st.session_state.get(
                "username", "WattWise User"
            )
        )

    with col2:
        email = st.text_input(
            "Email Address",
            value=st.session_state.get(
                "email", "user@example.com"
            )
        )

    st.divider()

    # Energy Monitoring Settings
    st.subheader("Energy Monitoring")

    col1, col2 = st.columns(2)

    with col1:
        monitoring_interval = st.selectbox(
            "Monitoring Interval",
            ["5 Minutes", "15 Minutes", "30 Minutes", "1 Hour"],
            index=3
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

    summary = get_data("summary/")

    col1, col2 = st.columns(2)

    with col1:
        st.info("Application: WattWise")

    with col2:
        st.info("Environment: Development")

    if summary:

        st.write("**Dataset Information**")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Historical Readings",
                f"{summary['total_readings']:,}"
            )

        with col2:
            st.metric(
                "Average Usage",
                f"{summary['average_usage_kw']:.3f} kW"
            )

    st.caption(
        "Version 1.0.0 | Smart Energy Intelligence System"
    )

    if st.button("Save Settings", type="primary"):

        st.session_state["username"] = username
        st.session_state["email"] = email

        st.session_state["monitoring_interval"] = (
            monitoring_interval
        )

        st.session_state["energy_limit"] = energy_limit

        st.session_state["email_notifications"] = (
            email_notifications
        )

        st.session_state["high_alerts"] = high_alerts
        st.session_state["medium_alerts"] = medium_alerts

        st.success(
            "Settings saved for the current session."
        )

        st.caption(
            "Preferences are not yet stored permanently "
            "in the backend."
        )
