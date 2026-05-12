import app.config  # load_dotenv before routes import embedding clients

from fastapi import FastAPI

from app.routes.chat import router as chat_router
from app.routes.upload import router as upload_router

app = FastAPI(
    title="Conversational AI Chatbot"
)

app.include_router(chat_router)
app.include_router(upload_router)

@app.get("/")

def home():
    return {
        "message": "AI Chatbot API Running"
    }