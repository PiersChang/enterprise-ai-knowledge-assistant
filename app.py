import os
import streamlit as st
from dotenv import load_dotenv

from src.pdf_loader import load_pdf_text
from src.text_splitter import split_documents
from src.vector_store import build_vector_store
from src.qa_chain import generate_answer

# 載入 .env 環境變數
load_dotenv()

def get_openai_api_key():
    """
    優先讀取 Streamlit Cloud 的 secrets，
    若沒有，再退回本機 .env 的環境變數。
    """
    if "OPENAI_API_KEY" in st.secrets:
        return st.secrets["OPENAI_API_KEY"]
    return os.getenv("OPENAI_API_KEY")


# -----------------------------
# 頁面基本設定
# -----------------------------
st.set_page_config(
    page_title="Enterprise AI Knowledge Assistant",
    page_icon="📄",
    layout="wide"
)

# -----------------------------
# 初始化 session_state
# -----------------------------
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "documents_ready" not in st.session_state:
    st.session_state.documents_ready = False

if "messages" not in st.session_state:
    st.session_state.messages = []

if "source_docs" not in st.session_state:
    st.session_state.source_docs = []

# -----------------------------
# 頁面標題
# -----------------------------
st.title("📄 Enterprise AI Knowledge Assistant")
st.caption("Upload enterprise documents and chat with your knowledge base.")

# -----------------------------
# 檢查 API Key
# -----------------------------
api_key = get_openai_api_key()

if not api_key:
    st.error("找不到 OPENAI_API_KEY，請確認本機 .env 或 Streamlit Cloud Secrets 設定正確。")
    st.stop()

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    st.header("⚙️ 控制面板")

    uploaded_files = st.file_uploader(
        "Upload PDF documents",
        type=["pdf"],
        accept_multiple_files=True
    )

    build_clicked = st.button("📚 Build Knowledge Base", use_container_width=True)
    clear_chat_clicked = st.button("🗑️ Clear Chat", use_container_width=True)

    st.markdown("---")
    st.markdown("### 📌 使用方式")
    st.markdown(
        """
1. 上傳 PDF 文件  
2. 點擊 **Build Knowledge Base**  
3. 在下方輸入問題開始聊天
        """
    )

# -----------------------------
# 清除聊天紀錄
# -----------------------------
if clear_chat_clicked:
    st.session_state.messages = []
    st.session_state.source_docs = []
    st.success("聊天紀錄已清除。")

# -----------------------------
# 建立知識庫
# -----------------------------
if build_clicked:
    if not uploaded_files:
        st.warning("請先上傳至少一份 PDF 文件。")
    else:
        with st.spinner("正在讀取 PDF 並建立知識庫..."):
            # 1. 讀取 PDF
            documents = load_pdf_text(uploaded_files)

            # 2. 切 chunks
            chunked_docs = split_documents(documents)

            # 3. 建立向量資料庫
            vector_store = build_vector_store(chunked_docs, api_key)

            # 存入 session_state，避免每次問答都重建
            st.session_state.vector_store = vector_store
            st.session_state.documents_ready = True

        st.success(
            f"知識庫建立完成！共讀取 {len(documents)} 份文件，切出 {len(chunked_docs)} 個 chunks。"
        )

# -----------------------------
# 主畫面狀態提示
# -----------------------------
if not st.session_state.documents_ready:
    st.info("請先在左側上傳 PDF，並點擊「Build Knowledge Base」。")

# -----------------------------
# 顯示聊天紀錄
# -----------------------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -----------------------------
# 問題輸入區
# -----------------------------
query = st.chat_input("請輸入你的問題...")

if query:
    # 尚未建立知識庫
    if not st.session_state.documents_ready or st.session_state.vector_store is None:
        st.warning("請先上傳文件並建立知識庫。")
    else:
        # 顯示使用者訊息
        st.session_state.messages.append({
            "role": "user",
            "content": query
        })

        with st.chat_message("user"):
            st.markdown(query)

        # AI 回答
        with st.chat_message("assistant"):
            with st.spinner("AI 正在分析文件並產生答案..."):
                # 先做相似度搜尋
                retrieved_docs = st.session_state.vector_store.similarity_search(query, k=3)

                # 產生答案
                answer = generate_answer(query, retrieved_docs, api_key)

                # 顯示答案
                st.markdown(answer)

                # 顯示來源
                with st.expander("📚 參考來源", expanded=False):
                    for i, doc in enumerate(retrieved_docs, start=1):
                        st.markdown(f"**Source {i}**")
                        st.markdown(f"- 來源檔案：`{doc.metadata['source']}`")
                        st.markdown(f"- Chunk ID：`{doc.metadata['chunk_id']}`")
                        st.markdown(doc.page_content)
                        st.divider()

                # 存下這次來源，若你之後想擴充功能可直接用
                st.session_state.source_docs = retrieved_docs

        # 存入聊天紀錄
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })