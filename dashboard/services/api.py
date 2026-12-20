import requests
import streamlit as st

API_BASE_URL = "http://127.0.0.1:8000"


def get_data(endpoint, params=None):
    url = f"{API_BASE_URL}/{endpoint.lstrip('/')}"

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        st.error(f"Backend API error: {error}")
        return None
