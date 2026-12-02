# Enterprise Knowledge Copilot

An AI-powered document question-answering application that helps users retrieve information from enterprise documents using Retrieval-Augmented Generation (RAG).

## Overview

Enterprise Knowledge Copilot allows users to upload PDF and TXT documents and ask questions about their contents. It retrieves relevant document chunks and uses Google Gemini to generate answers grounded in the retrieved information.

If the requested information is not available in the documents, the application returns a fallback response instead of inventing an answer.

## Features

- Upload PDF and TXT documents
- Extract and split document content into chunks
- Generate embeddings using Google Gemini
- Store and retrieve embeddings using ChromaDB
- Ask questions using natural language
- Generate answers using Gemini
- Display relevant source documents and page numbers
- Handle questions when information is unavailable
- Prevent duplicate file uploads
- Enforce a 10 MB upload limit

## Tech Stack

- **Language:** Python
- **LLM:** Google Gemini
- **Framework:** LangChain
- **Embeddings:** Gemini Embedding
- **Vector Database:** ChromaDB
- **Backend:** FastAPI
- **Frontend:** Streamlit

## Architecture

1. User uploads a PDF or TXT document.
2. The backend extracts its content.
3. The text is split into smaller chunks.
4. Gemini generates embeddings for the chunks.
5. ChromaDB stores the embeddings.
6. The user asks a question.
7. The retriever finds relevant document chunks.
8. Gemini generates an answer using the retrieved context.
9. The application displays the answer and its sources.

## Project Structure

```text
enterprise-knowledge-copilot/
├── backend/
│   ├── api/
│   ├── services/
│   └── main.py
├── documents/
├── frontend/
│   └── app.py
├── tests/
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/AbhiGlitch/enterprise-knowledge-copilot.git
cd enterprise-knowledge-copilot
```

### 2. Create a virtual environment

```bash
python -m venv myvenv
```

Activate it on Windows:

```powershell
myvenv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Use your own Google Gemini API key. Do not upload the `.env` file to GitHub.

### 5. Start the backend

```bash
uvicorn backend.main:app --reload
```

Backend API documentation:

http://127.0.0.1:8000/docs

### 6. Start the frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/app.py
```

Frontend:

http://localhost:8501

## Sample Documents

The repository includes fictional sample enterprise documents for testing:

- Employee Handbook
- IT Security Guide

## Future Improvements

- Deploy the application online
- Add document management through the user interface
- Improve retrieval quality and evaluation
- Add more document formats

## Author

**Abhi**

GitHub: https://github.com/AbhiGlitch