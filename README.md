# Enterprise Knowledge Copilot

An AI-powered document question-answering system that uses **Retrieval-Augmented Generation (RAG)** to retrieve information from enterprise documents and generate context-aware answers using Google Gemini.

## Live Demo

- **Frontend:** https://enterprise-knowledge-frontend-idzz.onrender.com
- **Backend API:** https://enterprise-knowledge-backend-73yq.onrender.com
- **API Documentation:** https://enterprise-knowledge-backend-73yq.onrender.com/docs

## Overview

Enterprise Knowledge Copilot allows users to upload PDF and TXT documents and ask questions about their content using natural language.

The application processes uploaded documents, converts text into vector embeddings, and stores them in ChromaDB. When a user asks a question, the system retrieves relevant document chunks and passes them to Google Gemini to generate an answer.

The application also provides source references and a fallback response when the requested information is not available in the documents.

## Features

- Upload PDF and TXT documents
- Extract and split document content into chunks
- Generate embeddings using Google Gemini
- Store document embeddings in ChromaDB
- Retrieve relevant information using similarity search
- Generate context-aware answers using Gemini
- Display source documents and page numbers
- Handle questions when information is unavailable
- Prevent duplicate document uploads
- Validate file uploads

## Tech Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| LLM | Google Gemini |
| Framework | LangChain |
| Embedding Model | Gemini Embedding |
| Vector Database | ChromaDB |
| Backend | FastAPI |
| Frontend | Streamlit |
| Deployment | Render |

## Architecture

1. User uploads a PDF or TXT document.
2. FastAPI receives and processes the document.
3. Document content is extracted and split into smaller chunks.
4. Gemini generates vector embeddings.
5. ChromaDB stores the document embeddings.
6. User submits a natural-language question.
7. The retriever searches for relevant document chunks.
8. Retrieved context is passed to Gemini.
9. Gemini generates an answer based on the retrieved information.
10. The application displays the answer along with its source references.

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

Activate on Windows:

```powershell
myvenv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Never commit your `.env` file or expose your API key.

### 5. Start the backend

```bash
uvicorn backend.main:app --reload
```

Backend documentation:

http://127.0.0.1:8000/docs

### 6. Start the frontend

Open another terminal and run:

```bash
streamlit run frontend/app.py
```

Frontend:

http://localhost:8501

## Deployment

The application is deployed on Render using separate backend and frontend services.

- FastAPI handles document processing and question-answering requests.
- Streamlit provides the user interface.
- The frontend communicates with the backend through the `API_URL` environment variable.

**Deployment note:** The current Render Free deployment uses local vector storage. Data may be lost when the backend restarts, so documents may need to be uploaded again.

## Future Improvements

- Integrate persistent cloud vector storage
- Add document listing and deletion through the UI
- Improve retrieval accuracy and evaluation
- Add user authentication
- Support additional document formats

## Author

**Abhi**

GitHub: https://github.com/AbhiGlitch
