from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .retriever import Retriever
from .answer import make_answer

retriever = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global retriever
    try:
        retriever = Retriever()
        yield
    finally:
        retriever = None

app = FastAPI(
    title="NidusLab PDF Chatbot",
    version="1.0.0",
    description="Question answering grounded in Machine Learning Essentials.",
    lifespan=lifespan,
)

class AskRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=2000)

@app.get('/health')
def health():
    return {'status': 'ok', 'index_loaded': retriever is not None}

@app.post('/ask')
def ask(payload: AskRequest):
    global retriever
    q = payload.question.strip()
    if not q:
        raise HTTPException(status_code=422, detail='Question must not be empty.')
    try:
        if retriever is None:
            retriever = Retriever()
        matches = retriever.search(q)
        return make_answer(q, matches)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'Question processing failed: {type(e).__name__}')
