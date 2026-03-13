from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents, chunk_size=800, chunk_overlap=150):
    """
    將 PDF 全文切成多個文字區塊（chunks）

    參數：
    documents : list
        格式如下：
        [
            {
                "source": "file1.pdf",
                "content": "PDF 全文內容"
            }
        ]

    chunk_size : int
        每個 chunk 的最大字元數

    chunk_overlap : int
        相鄰 chunk 之間重疊的字元數
        這樣可以避免重要資訊剛好被切斷

    回傳：
    chunked_docs : list
        格式如下：
        [
            {
                "source": "file1.pdf",
                "chunk_id": 0,
                "content": "某一小段文字"
            }
        ]
    """

    # 建立 LangChain 的文字切分器
    # RecursiveCharacterTextSplitter 會優先依照段落、換行、句子去切，
    # 比直接硬切字串更自然，效果通常比較好
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", "。", ".", " ", ""]
    )

    # 用來存放切好的 chunks
    chunked_docs = []

    # 逐份文件處理
    for doc in documents:
        source = doc["source"]
        content = doc["content"]

        # 將單份文件切成多個 chunks
        chunks = text_splitter.split_text(content)

        # 將每個 chunk 包裝成統一格式
        for idx, chunk in enumerate(chunks):
            chunked_docs.append({
                "source": source,     # 來源檔名
                "chunk_id": idx,      # 該文件中的 chunk 編號
                "content": chunk      # chunk 內容
            })

    return chunked_docs