import streamlit as st
from sentence_transformers import SentenceTransformer
import google.generativeai as genai
from rag_engine import load_thesis_text, split_into_chunks, build_vector_db, ask_thesis_bot

st.set_page_config(
    page_title=" Thesis Assistant",
    page_icon="🤖",
    layout="wide"
)

# ---- Custom Styling ----
st.markdown("""
    <style>
    .main, .stApp { background-color: #0E0E10; }
    
    [data-testid="stSidebar"] { background-color: #1C1C1F; }
    
    .stChatMessage { 
        border-radius: 12px; 
        padding: 8px;
        background-color: #1C1C1F;
        border: 1px solid #FF8C42;
    }
    
    div[data-testid="stChatMessageContent"] { 
        font-size: 16px;
        color: #F5F0E8;
    }
    
    h1, h2, h3 { color: #FF8C42 !important; }
    
    .stButton button {
        background-color: #FF8C42;
        color: #0E0E10;
        border: none;
        border-radius: 8px;
        font-weight: 600;
    }
    
    .stButton button:hover {
        background-color: #FFA866;
        color: #0E0E10;
    }
    
    [data-testid="stChatInput"] {
        border: 1px solid #FF8C42;
        border-radius: 10px;
    }
    
    .stMarkdown a { color: #FF8C42; }
    </style>
""", unsafe_allow_html=True)
# ---- Sidebar ----
with st.sidebar:
    st.image("https://api.dicebear.com/7.x/bottts/svg?seed=ThesisBot", width=100)
    st.title("🤖 Thesis Assistant")
    st.markdown("Built by **Yashika Seth**")
    st.markdown("*MCA Graduate | Data Science & ML*")
    st.divider()

    st.markdown("### 📄 About This Bot")
    st.markdown(
        "A hybrid AI assistant combining **RAG** (Retrieval Augmented "
        "Generation) with **Gemini LLM** — ask about my thesis on "
        "*Centralized vs Federated Transformer Learning for Stock Prediction*, "
        "or ask anything else!"
    )
    st.divider()

    st.markdown("### 💡 Try Asking")
    sample_questions = [
        "What is the main objective of this thesis?",
        "What was the MAPE for the federated model?",
        "How does federated learning preserve privacy?",
        "What is the capital of France?",
    ]
    for q in sample_questions:
        if st.button(q, use_container_width=True):
            st.session_state.pending_question = q

    st.divider()
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.markdown("[GitHub](https://github.com/yashika190) · [LinkedIn](#)")

# ---- Main Chat Area ----
st.title("💬  Hybrid AI Assistant")
st.caption("RAG + Gemini · Ask about my thesis or chat generally")

API_KEY = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=API_KEY)
gemini_model = genai.GenerativeModel('models/gemini-3.5-flash')

@st.cache_resource
def setup_rag():
    embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
    full_text = load_thesis_text("yashikathesis.docx")
    thesis_chunks = split_into_chunks(full_text)
    thesis_index = build_vector_db(thesis_chunks, embedding_model)
    return embedding_model, thesis_index, thesis_chunks

with st.spinner("Loading thesis knowledge base..."):
    embedding_model, thesis_index, thesis_chunks = setup_rag()

if "messages" not in st.session_state:
    st.session_state.messages = []

# Show welcome message if no chat yet
if not st.session_state.messages:
    st.info("👋 Hi! I'm  AI assistant. Ask me about her thesis, or anything else on your mind!")

for msg in st.session_state.messages:
    avatar = "🧑‍💻" if msg["role"] == "user" else "🤖"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])

# Handle sidebar button clicks
user_input = st.chat_input("Ask a question...")
if "pending_question" in st.session_state:
    user_input = st.session_state.pending_question
    del st.session_state.pending_question

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(user_input)

    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Thinking..."):
            answer = ask_thesis_bot(user_input, embedding_model, thesis_index, thesis_chunks, gemini_model)
            st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
    st.rerun()