from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
load_dotenv()

from backend.service import ai_search

app = FastAPI(title="AI Search Engine API")

class SearchRequest(BaseModel):
    query: str

class SearchResponse(BaseModel):
    answer: str

@app.post("/search", response_model=SearchResponse)
def search(request: SearchRequest):
    result = ai_search(request.query)
    return {"answer": result}
