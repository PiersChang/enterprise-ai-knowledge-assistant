## 📷 Preview
![Demo Screenshot](assets/demo.png)

# 📄 Enterprise AI Knowledge Assistant

A RAG-based AI document QA system that allows users to upload PDF documents, build a knowledge base, and ask questions through a chat-style interface with source-grounded answers.

---

## 🚀 Features

- Multi-PDF upload
- PDF text extraction with PyMuPDF
- Intelligent text chunking
- OpenAI embeddings for semantic understanding
- FAISS vector database for similarity search
- Retrieval-Augmented Generation (RAG)
- Chat-style UI built with Streamlit
- Source-grounded answers with reference display

---

## 🧠 Tech Stack

- Python
- Streamlit
- OpenAI API
- LangChain
- FAISS
- PyMuPDF
- python-dotenv

---

## 📂 Project Structure

```bash
enterprise-ai-knowledge-assistant/
│
├─ app.py
├─ requirements.txt
├─ .env
├─ .gitignore
├─ README.md
│
└─ src/
   ├─ pdf_loader.py
   ├─ text_splitter.py
   ├─ vector_store.py
   └─ qa_chain.py
   
##⚙️ How It Works
Upload one or more PDF documents
Extract text from PDF files using PyMuPDF
Split text into chunks for better retrieval
Convert chunks into embeddings using OpenAI
Store vectors in FAISS
Retrieve the most relevant chunks based on user query
Generate answers using an LLM with retrieved context
Display answers along with source references

##🖥️ Demo Workflow
Upload PDF documents
Click Build Knowledge Base
Ask questions in the chat interface
Review AI-generated answers
Expand source references for verification

##💡 Example Use Cases
Internal knowledge base assistant
Employee handbook Q&A
Policy and SOP document search
Resume / portfolio document analysis
Enterprise document copilot

##📌 Key Highlights
Built an end-to-end RAG pipeline from scratch
Improved Chinese PDF parsing by switching from pypdf to PyMuPDF
Designed a source-grounded QA flow to reduce hallucination
Implemented a chat-style enterprise assistant UI using Streamlit session state

▶️ Installation
git clone <your-repo-url>
cd enterprise-ai-knowledge-assistant
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

Create a .env file in the project root:
OPENAI_API_KEY=your_api_key_here

Run the app:
streamlit run app.py

##📷 Preview
Add your demo screenshot here.

##🔮 Future Improvements
OCR fallback for image-based PDFs
Support for DOCX / TXT files
Chat memory across sessions
Persistent vector database storage
Deploy to Streamlit Cloud
User authentication for enterprise scenarios

##👨‍💻 Author
Developed by PiersChang