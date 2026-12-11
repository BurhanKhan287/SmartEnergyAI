# SmartEnergyAI
An AI-powered energy monitoring system that forecasts electricity consumption using machine learning, detects unusual usage patterns, and provides interactive visualizations, historical insights, and automated alerts through a Streamlit dashboard, FastAPI backend, SQLite database, and n8n workflows.

Project Description — Smart Energy Intelligence System
Smart Energy Intelligence System is an AI-powered electricity consumption monitoring, forecasting, and anomaly detection application designed to analyze historical energy usage, predict future electricity consumption, and identify unusual consumption patterns.

The system uses machine learning algorithms to understand electricity usage trends and provide actionable insights that can help users monitor and manage energy consumption more efficiently.

It processes historical electricity consumption data using Python, Pandas, and NumPy. Machine learning models, including Linear Regression and Random Forest Regression, are implemented to forecast future electricity demand, while Isolation Forest is used to detect abnormal consumption patterns that deviate from normal usage behavior.

A FastAPI backend connects the machine learning models with the application, while an SQLite database stores historical readings, forecasts, and detected anomalies. A Streamlit-based interactive dashboard provides users with visual representations of consumption trends, future predictions, anomaly alerts, historical records, and energy efficiency insights.

Additionally, n8n automation is integrated to trigger alerts when unusual electricity consumption is detected and generate scheduled energy reports.

The project aims to demonstrate how artificial intelligence, machine learning, data analytics, backend development, and workflow automation can work together to create an intelligent energy monitoring solution.
Main objectives
1. Forecast future electricity consumption using machine learning.
2. Detect unusual or unexpected electricity usage.
3. Visualize historical and predicted consumption through an interactive dashboard.
4. Maintain a database of consumption records, forecasts, and anomalies.
5. Automate anomaly notifications and periodic energy reports.
6. Provide data-driven insights to support more efficient electricity usage.
Expected final outcome
A fully integrated web-based application where users can monitor electricity consumption, view AI-generated forecasts, identify abnormal usage, explore historical trends, and receive automated notifications — all through one centralized dashboard.

Project category: Artificial Intelligence, Machine Learning, Predictive Analytics, and Workflow Automation.

Dataset: UCI Individual Household Electric Power Consumption Dataset.

Important scope note: Our initial implementation will use historical household electricity data rather than live hardware sensors. This allows us to build and demonstrate the complete software system without requiring physical electricity-monitoring equipment.
