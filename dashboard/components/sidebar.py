import streamlit as st


def show_sidebar():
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
    return selected_page
