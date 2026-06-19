from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)

if __name__ == "__main__":

    query = "Apa itu penelitian kuantitatif?"

    docs = retriever.invoke(query)

    print("=" * 50)

    for i, doc in enumerate(docs, 1):

        print(f"\nDokumen {i}")

        print(doc.page_content)

        print("-" * 50)