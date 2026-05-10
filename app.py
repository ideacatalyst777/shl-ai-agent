from fastapi import FastAPI
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import json
import google.generativeai as genai

# -----------------------------------
# 🔑 GEMINI SETUP
# -----------------------------------
genai.configure(api_key="YOUR_GEMINI_API_KEY")
llm = genai.GenerativeModel("gemini-1.5-flash")

# -----------------------------------
# 🚀 FASTAPI APP
# -----------------------------------
app = FastAPI()

# -----------------------------------
# 🤖 LOAD EMBEDDING MODEL
# -----------------------------------
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# -----------------------------------
# 📦 LOAD DATA
# -----------------------------------
with open("detailed_catalog.json", "r", encoding="utf-8") as f:
    catalog = json.load(f)

# -----------------------------------
# 🔍 LOAD FAISS INDEX
# -----------------------------------
index = faiss.read_index("shl_index.faiss")

# -----------------------------------
# 📩 REQUEST MODEL
# -----------------------------------
class ChatRequest(BaseModel):
    message: str

# -----------------------------------
# ❤️ HEALTH CHECK
# -----------------------------------
@app.get("/health")
def health():
    return {"status": "ok"}

# -----------------------------------
# 💬 MAIN CHAT ENDPOINT
# -----------------------------------
@app.post("/chat")
def chat(req: ChatRequest):

    query = req.message.lower()

    # ==================================
    # 🧠 STEP 3: CONVERSATIONAL LOGIC
    # ==================================

    if "assessment" in query and "role" not in query:
        return {
            "question": "Which job role are you hiring for? (e.g. Developer, Analyst, Manager)"
        }

    if "developer" in query and not any(x in query for x in ["python", "java", "react"]):
        return {
            "question": "Which technology should the developer assessment focus on?"
        }

    if "test" in query and len(query.split()) < 5:
        return {
            "question": "Can you specify skill or role for the test?"
        }

    # ==================================
    # 🔍 STEP 4: FAISS RETRIEVAL
    # ==================================

    query_embedding = model.encode([req.message], normalize_embeddings=True)
    query_embedding = np.array(query_embedding, dtype="float32")

    distances, indices = index.search(query_embedding, 5)

    results = []
    for i in indices[0]:
        if i != -1:
            results.append(catalog[i])

    # ==================================
    # 🤖 STEP 4: GEMINI RAG
    # ==================================

    context = "\n".join([
        f"{r.get('name','')} - {r.get('description','')}"
        for r in results
    ])

    prompt = f"""
You are an expert SHL assessment recommendation assistant.

User Query:
{req.message}

Available Assessments:
{context}

Task:
1. Recommend the best assessments
2. Explain why each is suitable
3. Do NOT hallucinate or add new data
4. Be concise and structured
"""

    response = llm.generate_content(prompt)

    # ==================================
    # ✅ FINAL RESPONSE
    # ==================================

    return {
        "user_query": req.message,
        "recommendations": results,
        "ai_explanation": response.text
    }