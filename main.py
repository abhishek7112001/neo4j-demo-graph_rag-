from fastapi import FastAPI
from pydantic import BaseModel
from rag import retrieve_from_graph, generate_answer

app = FastAPI()

class QueryRequest(BaseModel):
    question: str

@app.post("/ask")
def ask_question(request: QueryRequest):

    graph_data = retrieve_from_graph(request.question)
    answer = generate_answer(request.question, graph_data)

    return {
        "graph_data": graph_data,
        "answer": answer
    }