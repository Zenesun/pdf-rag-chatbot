import streamlit as st
import httpx

BACKEND_URL = "http://localhost:8000"

st.set_page_config(
    page_title="PDF RAG Chatbot",
    page_icon="📄",
    layout="wide"
)

st.title("📄 PDF RAG Chatbot")

st.write(
    "Upload a PDF document and ask questions about its content."
)


def check_backend_health():
    try:
        response = httpx.get(
            f"{BACKEND_URL}/health",
            timeout=5.0
        )

        response.raise_for_status()

        return response.json()

    except httpx.HTTPError:
        return None


backend_status = check_backend_health()

if backend_status:
    st.success("Backend is connected!")

    st.json(backend_status)

else:
    st.error("Backend is unavailable. Please check if FastAPI is running.")