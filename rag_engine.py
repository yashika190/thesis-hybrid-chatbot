from docx import Document
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import google.generativeai as genai
import time

def load_thesis_text(filepath="yashikathesis.docx"):
    doc = Document(filepath)
    full_text = ""
    for para in doc.paragraphs:
        full_text += para.text + "\n"
    return full_text

def split_into_chunks(text, chunk_size=500, overlap=50):
    text = "\n".join([line for line in text.split("\n") if line.strip() != ""])
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks

def build_vector_db(chunks, embedding_model):
    embeddings = embedding_model.encode(chunks, show_progress_bar=False)
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings))
    return index

def ask_thesis_bot(query, embedding_model, thesis_index, thesis_chunks, gemini_model, top_k=3, retries=3):
    query_embedding = embedding_model.encode([query])
    distances, indices = thesis_index.search(np.array(query_embedding), k=top_k)
    context = "\n\n".join([thesis_chunks[idx] for idx in indices[0]])

    prompt = f"""You are Yashi's helpful thesis assistant. Answer the question using the context below.
If the context doesn't contain the answer, use your own general knowledge to answer instead.

Context:
{context}

Question: {query}

Answer:"""

    for attempt in range(retries):
        try:
            response = gemini_model.generate_content(prompt)
            return response.text
        except Exception as e:
            print(f"❌ REAL ERROR: {e}")  # This will show in terminal!
            time.sleep(5)

    return "Gemini servers seem busy right now. Please try again shortly."