from fastapi import FastAPI

app = FastAPI(
    title="PDF RAG Chatbot",
    description="A simple chatbot for asking questions about PDF documents.",
    version="0.1.0"
)


@app.get("/")
def root():
    return {"message": "PDF RAG Chatbot API is running!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}