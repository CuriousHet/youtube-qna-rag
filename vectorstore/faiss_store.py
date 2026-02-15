from langchain_community.vectorstores import FAISS

def build_vector_store(docs, embeddings):
    return FAISS.from_documents(docs, embeddings)