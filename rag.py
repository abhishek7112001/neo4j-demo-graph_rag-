from graph import graph_db
from transformers import pipeline
from huggingface_hub import login
import os
from dotenv import load_dotenv

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

# Login using token
login(token=HF_TOKEN)

# Load model with authentication
generator = pipeline(
    "text-generation",
    model="google/flan-t5-base",
    max_new_tokens=256,
    token=HF_TOKEN
)

def retrieve_from_graph(question):

    if "Christopher Nolan" in question:
        query = """
        MATCH (a:Actor)-[:ACTED_IN]->(m:Movie)<-[:DIRECTED]-(d:Director {name:'Christopher Nolan'})
        RETURN a.name AS actor, m.title AS movie
        """
        return graph_db.run_query(query)

    return []



def generate_answer(question, graph_data):

    if not graph_data:
        return "No relevant data found in graph."

    context = "\n".join(
        [f"{item['actor']} acted in {item['movie']}"
         for item in graph_data]
    )

    prompt = f"""
    Use the following graph evidence to answer the question.

    Graph Evidence:
    {context}

    Question:
    {question}

    Answer:
    """

    result = generator(prompt)
    return result[0]["generated_text"]