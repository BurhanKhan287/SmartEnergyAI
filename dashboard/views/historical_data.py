import streamlit as st
import matplotlib.pyplot as plt


def show():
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
