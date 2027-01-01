import os, time
import streamlit as st
from rag import Index, LLM

st.title("Private syllabus assistant")
st.caption(f"Runs on this laptop with {LLM}. Your document is not sent anywhere.")

if not os.path.exists("document.pdf"):
    st.error("Put your PDF in this folder and name it document.pdf")
    st.stop()

@st.cache_resource(show_spinner="Reading the document (first run only)...")
def load():
    return Index()

index = load()
q = st.text_input("Ask a question")
if q:
    start = time.time()
    with st.spinner("Thinking..."):
        answer, hits = index.ask(q)
    st.write(answer)
    st.caption(f"{time.time() - start:.1f} seconds")
    st.subheader("Passages used")
    for page, text in hits:
        with st.expander(f"PDF page {page}"):
            st.write(text)
