import streamlit as st
from utils import create_vectorstore

# Load data
with open("data/medical_data.txt", "r") as f:
    text = f.read()

db = create_vectorstore(text)

st.title("Medical FAQ Chatbot")

query = st.text_input("Ask your question:")

if query:
    docs = db.similarity_search(query)

    st.write("Answer:")
    st.write(docs[0].page_content)
