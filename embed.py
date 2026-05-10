import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Load detailed data
with open("detailed_catalog.json", "r", encoding="utf-8") as f:
    assessments = json.load(f)

# Create searchable text
documents = []

for item in assessments:
    text = f"""
    Name: {item.get('name', '')}
    Description: {item.get('description', '')}
    Job Level: {item.get('job_level', '')}
    Languages: {item.get('languages', '')}
    Test Type: {item.get('test_type', '')}
    Remote Testing: {item.get('remote_testing', '')}
    Adaptive: {item.get('adaptive_support', '')}
    URL: {item.get('url', '')}
    """
    documents.append(text)

print("Loading embedding model...")

model = SentenceTransformer('all-MiniLM-L6-v2')

print("Generating embeddings...")

embeddings = model.encode(documents)

embeddings = np.array(embeddings).astype("float32")

# Create FAISS index
dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

# Save index
faiss.write_index(index, "shl_index.faiss")

# Save documents
with open("documents.json", "w", encoding="utf-8") as f:
    json.dump(documents, f)

# Save original assessments
with open("final_data.json", "w", encoding="utf-8") as f:
    json.dump(assessments, f, indent=2)

print("Embedding + Index creation completed!")