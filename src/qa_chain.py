from langchain_openai import ChatOpenAI


def generate_answer(query, retrieved_docs):
    """
    根據使用者問題與檢索到的文件片段，產生 AI 回答
    """

    # 將檢索到的 chunks 組成 context
    context = "\n\n".join([
        f"來源：{doc.metadata['source']} | Chunk ID：{doc.metadata['chunk_id']}\n{doc.page_content}"
        for doc in retrieved_docs
    ])

    # 建立聊天模型
    llm = ChatOpenAI(
        model="gpt-4.1-mini",
        temperature=0
    )

    # 提示詞
    prompt = f"""
你是一個企業文件問答助理。
請根據提供的文件內容，回答使用者問題。

回答規則：
1. 只能根據提供的文件內容回答
2. 如果文件內容不足，請明確回答：「根據目前提供的文件內容，我找不到明確答案」
3. 回答請使用繁體中文
4. 回答要清楚、自然、像企業內部助理
5. 若可以，請整理成條列式重點，讓內容更容易閱讀
6. 不要編造文件中不存在的資訊

【文件內容】
{context}

【使用者問題】
{query}
"""

    response = llm.invoke(prompt)
    return response.content