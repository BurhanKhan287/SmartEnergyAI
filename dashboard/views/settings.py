import streamlit as st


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
