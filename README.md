# 📄 RAG Policy Assistant

A **Retrieval-Augmented Generation (RAG) Policy Assistant** that enables users to upload policy documents (PDFs) and ask natural language questions to receive accurate, context-aware answers. The application combines semantic search with Large Language Models (LLMs) to retrieve relevant document sections before generating responses, improving accuracy and reducing hallucinations. RAG systems work by retrieving relevant context from a knowledge source before generating an answer, allowing them to answer questions using up-to-date or private information rather than relying only on model training data.

---

## 🚀 Features

* 📄 Upload and process PDF policy documents
* 🔍 Semantic document retrieval using vector embeddings
* 🤖 AI-powered question answering with Retrieval-Augmented Generation (RAG)
* 💬 Natural language chat interface
* ⚡ Fast and accurate document search
* 📚 Context-aware responses with reduced hallucinations
* 🔒 Privacy-focused local document processing
* 📱 Simple and responsive user interface

---

## 🛠️ Tech Stack

### Frontend

* React.js
* HTML5
* CSS3
* JavaScript

### Backend

* Python
* FastAPI
* LangChain

### AI & RAG

* Ollama (Local LLM)
* Embedding Model
* Vector Database (Pinecone/FAISS/ChromaDB)
* Retrieval-Augmented Generation (RAG)

### Database

* Vector Store for Document Embeddings

---

## 📂 Project Structure

```text
rag-policy-assistant/
│
├── backend/
│   ├── app.py
│   ├── routes/
│   ├── services/
│   ├── utils/
│   ├── embeddings/
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── components/
│   ├── pages/
│   ├── assets/
│   └── package.json
│
├── data/
│   └── policy_documents/
│
├── README.md
└── .env.example
```

---

# ⚙️ Installation

## Clone the Repository

```bash
git clone https://github.com/praveensorout5/rag-policy-assistant.git

cd rag-policy-assistant
```

---

## Backend Setup

```bash
cd backend

python -m venv venv

source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run backend

```bash
uvicorn app:app --reload
```

---

## Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

---

# 📄 How It Works

1. Upload one or more policy PDF documents.
2. The system extracts text from the PDFs.
3. Documents are split into smaller chunks.
4. Each chunk is converted into vector embeddings.
5. Embeddings are stored in a vector database.
6. When a user asks a question:

   * The query is embedded.
   * The most relevant document chunks are retrieved.
   * Retrieved context is sent to the LLM.
   * The LLM generates a context-aware answer.

---

# 📌 Example Questions

* What is the leave policy?
* How many annual leaves are allowed?
* What are the work-from-home guidelines?
* Explain the reimbursement policy.
* What is the notice period?
* What are the company holidays?

---

# 📷 Application Workflow

```text
User Question
      │
      ▼
Embedding Model
      │
      ▼
Vector Database Search
      │
      ▼
Relevant Policy Chunks
      │
      ▼
Large Language Model
      │
      ▼
Generated Answer
```

---

# 🌟 Key Highlights

* Retrieval-Augmented Generation (RAG)
* Semantic Search
* Local AI Inference
* PDF Document Processing
* Context-Aware Responses
* Fast Policy Retrieval
* Scalable Architecture
* Easy Deployment

---

# 📦 Future Enhancements

* Multi-document support
* User authentication
* Chat history
* Role-based document access
* Citation of document sources
* OCR support for scanned PDFs
* Multi-language support
* Voice-based querying

---

# 👨‍💻 Author

**Praveen Kumar**

* GitHub: https://github.com/praveensorout5
* LinkedIn: https://www.linkedin.com/in/praveensorout5

---

# 📄 License

This project is licensed under the **MIT License**.

---

## ⭐ Support

If you found this project helpful, consider giving it a **⭐ Star** on GitHub and feel free to contribute by opening issues or submitting pull requests.
