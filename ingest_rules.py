import os
from langchain.document_loaders import TextLoader
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.vectorstores import FAISS

def build_vector_store():
    os.makedirs("vector_db", exist_ok=True)

    loader = TextLoader("pra_rules.txt")
    docs = loader.load()

    embeddings = OpenAIEmbeddings()
    db = FAISS.from_documents(docs, embeddings)

    db.save_local("vector_db/pra_faiss")
    print("Vector store created in vector_db/pra_faiss")
    print("Vector store setup placeholder — will be replaced later.")
    print("RAG ingestion placeholder — backend uses simulated rules for now.")



if __name__ == "__main__":
    build_vector_store()
