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

st.subheader("Upload a PDF document")

uploaded_file = st.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)

if uploaded_file is not None:
    if st.button("Upload PDF"):
        try:
            response = httpx.post(
                f"{BACKEND_URL}/upload",
                files={
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        "application/pdf"
                    )
                },
                timeout=30.0
            )

            response.raise_for_status()

            st.success("PDF uploaded successfully!")
            st.json(response.json())

        except httpx.HTTPStatusError as error:
            st.error(f"Upload failed: {error.response.text}")

        except httpx.HTTPError:
            st.error("Could not connect to the backend.")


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
