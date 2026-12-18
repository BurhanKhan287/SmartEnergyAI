import streamlit as st


def show():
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
