# 📄 Document-Based RAG Question Answering System

A production-style **Retrieval-Augmented Generation (RAG)** application built using **LangChain**, **FAISS**, **Hugging Face Embeddings**, and **Google Gemini**. This project enables users to ask natural language questions about a PDF document and receive accurate, context-aware answers generated from the document instead of relying solely on the LLM's pretrained knowledge.

---

## 📖 Overview

Large Language Models (LLMs) cannot reliably answer questions about private or custom documents without additional context. This project addresses that limitation by implementing a **Retrieval-Augmented Generation (RAG)** pipeline.

The application first converts a PDF into vector embeddings using a sentence transformer model and stores them in a FAISS vector database. When a user submits a query, the system retrieves the most relevant document chunks and provides them to Google Gemini, enabling grounded and context-aware responses.

---

## ✨ Features

* PDF document loading using LangChain
* Intelligent text chunking
* Sentence embedding generation with Hugging Face
* FAISS vector database for semantic search
* Similarity-based document retrieval
* Google Gemini integration for answer generation
* Prompt engineering for grounded responses
* Interactive Command Line Interface (CLI)
* Modular project structure for scalability

---

## 🛠️ Tech Stack

| Category               | Technologies                           |
| ---------------------- | -------------------------------------- |
| Programming Language   | Python                                 |
| LLM                    | Google Gemini 2.5 Flash                |
| Framework              | LangChain                              |
| Embedding Model        | sentence-transformers/all-MiniLM-L6-v2 |
| Vector Database        | FAISS                                  |
| PDF Processing         | PyPDF                                  |
| Environment Management | python-dotenv                          |

---

## 📂 Project Structure

```text
RAG_Generator/
│
├── app.py                     # Main CLI application
├── create_vector_db.py        # Creates and stores FAISS vector database
├── data/
│   └── sample.pdf
├── vector_store/
│   ├── index.faiss
│   └── index.pkl
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/RAG_Generator.git

cd RAG_Generator
```

---

### 2. Create a Virtual Environment

**Windows**

```bash
python -m venv venv

venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

You can generate a Gemini API key from **Google AI Studio**.

---

## 🚀 Usage

### Step 1 — Create the Vector Database

Run the following command once:

```bash
python create_vector_db.py
```

This script will:

* Load the PDF document
* Split the document into chunks
* Generate embeddings
* Create a FAISS vector database
* Save the vector database locally

---

### Step 2 — Start the Chatbot

```bash
python app.py
```

Example:

```text
Enter your question:

What is Retrieval-Augmented Generation?

AI Answer:

Retrieval-Augmented Generation (RAG) combines information retrieval with a Large Language Model by retrieving relevant document chunks and using them as context before generating an answer.
```

---

## 🔄 Project Workflow

```text
                     PDF Document
                          │
                          ▼
                  Load PDF (PyPDFLoader)
                          │
                          ▼
              Recursive Character Splitter
                          │
                          ▼
               Hugging Face Embeddings
                          │
                          ▼
                 FAISS Vector Database
                          │
                          ▼
                  Similarity Retriever
                          │
              User Question + Context
                          │
                          ▼
               Google Gemini 2.5 Flash
                          │
                          ▼
                 Context-Aware Response
```

---

## 🧠 Skills Demonstrated

* Retrieval-Augmented Generation (RAG)
* Semantic Search
* Prompt Engineering
* Vector Databases
* Document Processing
* Embedding Models
* LangChain Pipelines
* Large Language Model Integration
* Google Gemini API
* AI Application Development

---

## 📸 Output

```text
Enter your question:

What is Machine Learning?

--------------------------------------------------------

AI Answer:

Machine Learning is a subset of Artificial Intelligence that enables systems to learn from data and improve their performance without being explicitly programmed.
```

---

## 🔮 Future Enhancements

* Conversation Memory
* Multi-PDF Support
* FastAPI REST API
* Streamlit Web Interface
* Docker Deployment
* ChromaDB / Pinecone Integration
* Source Citation with Retrieved Chunks
* Chat History Persistence

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome. Feel free to fork this repository, open issues, or submit pull requests.

---

## 👨‍💻 Author

**Kunal Walunj**

Third-Year Artificial Intelligence & Data Science Engineering Student

Passionate about Machine Learning, Deep Learning, NLP, LLMs, and building production-ready AI applications.

---

## ⭐ Support

If you found this project useful, consider giving it a **⭐ Star** on GitHub. It helps others discover the project and motivates future improvements.
