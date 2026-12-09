
from fastapi import FastAPI, Query

from app.routes.chat import router as chat_router
from app.routes.system import router as system_router
from app.routes.user import router as auth_router
from app.routes.document import router as document_router
from app.routes.search import router as search_router


app = FastAPI(title="RBAC RAG System")


# Register application routers
app.include_router(chat_router)
app.include_router(system_router)
app.include_router(auth_router)
app.include_router(document_router)

# JWT-protected semantic search API
app.include_router(search_router)


# Existing placeholder endpoint
@app.get("/ask")
def ask_question(question: str = Query(...)):
    return {
        "your_question": question,
        "message": "Question received."
    }
