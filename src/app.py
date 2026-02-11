import streamlit as st
from loader import load_and_split
from vector_store import get_vector_store
from router import route_query

st.title("Enterprise Assistant (RAG + MCP Demo)")

if "db" not in st.session_state:
    docs = load_and_split("data/policy.txt")
    st.session_state.db = get_vector_store(docs)

query = st.text_input("Ask a question")

if query:
    answer = route_query(st.session_state.db, query)
    st.write(answer)
