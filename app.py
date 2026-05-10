
from fastapi import FastAPI
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import json

# Create FastAPI app
app = FastAPI()

# Load embedding model
print("Loading model...")
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# Load catalog data
with open("detailed_catalog.json", "r", encoding="utf-8") as f:
    catalog = json.load(f)

# Load FAISS index
index = faiss.read_index("shl_index.faiss")

print("API Ready!")

# Home route
@app.get("/")
def home():
    return {"message": "SHL AI Agent Running Successfully"}

# Search route
@app.get("/search")
def search(query: str):

    # Convert query into embedding
    query_embedding = model.encode([query])

    # Convert to numpy float32
    query_embedding = np.array(query_embedding).astype("float32")

    # Search FAISS index
    k = 5
    distances, indices = index.search(query_embedding, k)

    results = []

    # Collect top results
    for i in indices[0]:
        results.append(catalog[i])

    return {
        "query": query,
        "results": results
    }
