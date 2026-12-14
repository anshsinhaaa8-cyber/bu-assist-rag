import json
from pathlib import Path
import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

st.set_page_config(page_title="BU-Assist | Bennett University Helpdesk", page_icon="🎓")
st.title("BU-Assist: RAG-Grounded Campus Helpdesk")
st.caption("SCSE4041 Mini Project — Ansh Mohan (S24CSEU2614)")

P1_PROMPT = Path("prompts/final/P1.txt").read_text(encoding="utf-8")
P2_PROMPT = Path("prompts/final/P2.txt").read_text(encoding="utf-8")


@st.cache_resource
def load_retriever():
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    vectorstore = FAISS.load_local(
        "faiss_index", embeddings, allow_dangerous_deserialization=True
    )
    return vectorstore.as_retriever(search_kwargs={"k": 4})


def run_bu_assist(user_query: str) -> str:
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.1)

    p1_response = llm.invoke(
        [
            {"role": "system", "content": P1_PROMPT},
            {"role": "user", "content": user_query},
        ]
    ).content
    try:
        parsed = json.loads(p1_response)
        search_query = parsed.get("normalized_query", user_query)
        clarifying_q = parsed.get("clarifying_question")
    except json.JSONDecodeError:
        search_query = user_query
        clarifying_q = None

    retriever = load_retriever()
    docs = retriever.invoke(search_query)
    context_blocks = [
        f"[{d.metadata.get('document_name', 'Policy')}, Page {d.metadata.get('page', 0) + 1}]: {d.page_content}"
        for d in docs
    ]
    context_text = "\n\n".join(context_blocks)

    user_payload = (
        f"Student Query: {user_query}\n"
        f"Clarifying Note (if ambiguous): {clarifying_q}\n\n"
        f"Retrieved Policy Context:\n{context_text}"
    )
    answer = llm.invoke(
        [
            {"role": "system", "content": P2_PROMPT},
            {"role": "user", "content": user_payload},
        ]
    ).content
    return answer


if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask about Bennett University attendance, exams, fees, or hostel rules..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        reply = run_bu_assist(prompt)
        st.markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
