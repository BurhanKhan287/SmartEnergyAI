import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd


def show():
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
