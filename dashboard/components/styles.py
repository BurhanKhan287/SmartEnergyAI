import streamlit as st


def apply_styles():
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
