# 🤖 Hybrid AI Assistant

A hybrid AI chatbot combining **RAG (Retrieval Augmented Generation)** with **Google Gemini LLM** — built to answer questions about my MCA thesis on *Centralized vs Federated Transformer Learning for Stock Prediction*, or chat about anything generally.

## 🚀 Live Demo
👉 [thesis-bot.streamlit.app](https://thesis-bot.streamlit.app)

## 💡 How It Works

User Question → Embedding model converts question to vector → FAISS searches 339 thesis chunks for most relevant context → Context + Question sent to Gemini LLM → Smart, accurate answer generated!

## 🛠️ Tech Stack

| Component | Tool |
|-----------|------|
| LLM | Google Gemini API |
| Embeddings | sentence-transformers (all-MiniLM-L6-v2) |
| Vector DB | FAISS |
| Frontend | Streamlit |
| Document Parsing | python-docx |

## ✨ Features

- 📄 **Thesis-specific Q&A** — RAG retrieves exact relevant chunks from my thesis
- 🌍 **General knowledge** — Gemini answers anything beyond the thesis too
- 🔒 **Secure** — API key never exposed (Streamlit secrets + .gitignore)
- ⚡ **Fast** — Cached embedding setup via st.cache_resource
- 🎨 **Custom UI** — Warm orange dark theme

## 📁 Project Structure
thesis-hybrid-chatbot/

├── app.py              # Main Streamlit app

├── rag_engine.py        # RAG logic (chunking, embeddings, retrieval)

├── requirements.txt     # Dependencies

├── yashikathesis.docx   # Thesis document (source data)

└── .streamlit/

└── config.toml      # Theme configuration
## 🧠 About the Thesis

This chatbot is built on my MCA thesis:
> *"Next-Generation Stock Prediction through Centralized and Federated Transformer Learning on Single and Multi-Dataset Financial Data"*

Key results:
- Federated model R² = **0.9976**, MAPE = **2.41%**
- Centralized model R² = **0.9975**, MAPE = **2.51%**
- Federated Learning achieves comparable accuracy while preserving data privacy

## 👩‍💻 Built By

**Yashika Seth** — MCA Graduate, Guru Nanak Dev University
- 🔗 [GitHub](https://github.com/yashika190)
- 🔗 [LinkedIn](https://www.linkedin.com/in/your-linkedin-url-here/)
- 🚀 [Live App](https://thesis-bot.streamlit.app)