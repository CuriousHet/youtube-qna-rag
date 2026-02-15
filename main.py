from ingestion.youtube_loader import load_youtube_transcript
from ingestion.text_splitter import split_text
from embeddings.embedding_model import get_embedding_model
from vectorstore.faiss_store import build_vector_store
from retrieval.retriever import get_retriever 
from chains.rag_chain import build_rag_chain
from dotenv import load_dotenv

load_dotenv()

def main():

    video = "61rmMkEdySM"

    transcript = load_youtube_transcript(video)
    print("Transcript loaded successfully")

    documents = split_text(transcript)
    print("split success")

    embeddings = get_embedding_model()
    print("embedding success")

    vector_store = build_vector_store(documents, embeddings)
    print("vector store success")

    retriever = get_retriever(vector_store)
    print("retriever success")

    rag_chain = build_rag_chain(retriever)
    print("rag chain success")

    question = "summarizes this video"
    answer = rag_chain.invoke(question)

    print(answer)

if __name__ == "__main__":
    main()