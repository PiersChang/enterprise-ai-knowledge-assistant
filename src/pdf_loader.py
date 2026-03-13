import fitz  # PyMuPDF


def load_pdf_text(uploaded_files):
    """
    讀取多個 PDF 文件內容（使用 PyMuPDF，對中文 PDF 通常比較穩）

    參數：
    uploaded_files : Streamlit 上傳的 PDF 檔案列表

    回傳：
    documents : list
        每個元素為一個 dict，包含：
        {
            "source": "檔名.pdf",
            "content": "整份PDF的文字內容"
        }
    """

    documents = []

    for uploaded_file in uploaded_files:
        try:
            # 讀取上傳檔案的二進位內容
            pdf_bytes = uploaded_file.read()

            # 用 PyMuPDF 開啟 PDF
            pdf_doc = fitz.open(stream=pdf_bytes, filetype="pdf")

            full_text = ""

            # 逐頁擷取文字
            for page in pdf_doc:
                text = page.get_text("text")
                if text:
                    full_text += text + "\n"

            # 如果成功擷取到文字
            if full_text.strip():
                documents.append({
                    "source": uploaded_file.name,
                    "content": full_text.strip()
                })

        except Exception as e:
            print(f"Error reading {uploaded_file.name}: {e}")

    return documents