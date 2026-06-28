from fastapi import FastAPI
from routes.chat_routes import router

app = FastAPI(
    title="Banking RAG Backend"
)

app.include_router(
    router,
    prefix="/api"
)


@app.get("/")
def health():

    return {
        "status": "running"
    }