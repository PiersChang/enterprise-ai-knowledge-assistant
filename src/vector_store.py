from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document


def build_vector_store(chunked_docs):
    """
    將切好的 chunks 建立成 FAISS 向量資料庫

    參數：
    chunked_docs : list
        格式如下：
        [
            {
                "source": "file.pdf",
                "chunk_id": 0,
                "content": "某一段文字"
            }
        ]

    回傳：
    vector_store : FAISS
        可用來做相似度搜尋的向量資料庫
    """

    # 將自訂格式轉成 LangChain 的 Document 格式
    documents = []

    for chunk in chunked_docs:
        doc = Document(
            page_content=chunk["content"],  # 文字內容
            metadata={
                "source": chunk["source"],   # 來源檔名
                "chunk_id": chunk["chunk_id"]  # chunk 編號
            }
        )
        documents.append(doc)

    # 建立 OpenAI Embedding 模型
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

    # 建立 FAISS 向量資料庫
    vector_store = FAISS.from_documents(documents, embeddings)

    return vector_store