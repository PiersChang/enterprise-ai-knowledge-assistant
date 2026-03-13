from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document


def build_vector_store(chunked_docs, api_key):
    """
    將切好的 chunks 建立成 FAISS 向量資料庫
    """

    documents = []

    for chunk in chunked_docs:
        doc = Document(
            page_content=chunk["content"],
            metadata={
                "source": chunk["source"],
                "chunk_id": chunk["chunk_id"]
            }
        )
        documents.append(doc)

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        api_key=api_key
    )

    vector_store = FAISS.from_documents(documents, embeddings)
    return vector_store