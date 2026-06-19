from dotenv import load_dotenv
load_dotenv()

from typing import TypedDict

from langgraph.graph import StateGraph
from langchain_ollama import ChatOllama

from rag.retriever import retriever


# =========================
# STATE
# =========================

class GraphState(TypedDict):
    question: str
    context: str
    answer: str


# =========================
# MODEL GEMMA
# =========================

llm = ChatOllama(
    model="gemma3:4b",
    temperature=0.2
)


# =========================
# RETRIEVAL NODE
# =========================

def retrieve_node(state: GraphState):

    question = state["question"]

    docs = retriever.invoke(question)

    if not docs:
        return {
            "context": "Tidak ditemukan informasi yang relevan."
        }

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    return {
        "context": context
    }


# =========================
# GENERATE NODE
# =========================

def generate_node(state: GraphState):

    prompt = f"""
Anda adalah Research Assistant AI.

Tugas Anda membantu mahasiswa memahami:

1. Metodologi penelitian
2. Statistik penelitian
3. Penyusunan skripsi
4. Analisis judul penelitian

Gunakan konteks berikut untuk menjawab.

========================
KONTEKS
========================

{state["context"]}

========================
PERTANYAAN
========================

{state["question"]}

========================
ATURAN
========================

- Gunakan Bahasa Indonesia.
- Berikan jawaban yang jelas.
- Berikan jawaban yang akademis.
- Jika memungkinkan gunakan poin-poin.
- Jangan membuat informasi yang tidak terdapat pada konteks.
"""

    response = llm.invoke(prompt)

    return {
        "answer": response.content
    }


# =========================
# LANGGRAPH WORKFLOW
# =========================

builder = StateGraph(GraphState)

builder.add_node(
    "retrieve",
    retrieve_node
)

builder.add_node(
    "generate",
    generate_node
)

builder.set_entry_point(
    "retrieve"
)

builder.add_edge(
    "retrieve",
    "generate"
)

builder.set_finish_point(
    "generate"
)

graph = builder.compile()