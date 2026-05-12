# Conversational AI Chatbot with RAG and Tools

A modular Conversational AI chatbot built using FastAPI, OpenAI, LangChain, and FAISS.

This project supports:

- Multi-turn conversational chat
- Streaming responses
- Document Question Answering (RAG)
- PDF/Text document uploads
- Vector similarity search
- Tool calling (Web Search + Calculator)
- Session-based conversation memory

---

# Features

## Part 1 — Chat API

- Streaming AI responses
- Session-based chat history
- System prompt/persona support
- Multi-turn conversations

## Part 2 — RAG (Document Q&A)

- Upload PDF or TXT documents
- Chunk documents into smaller sections
- Generate embeddings using OpenAI
- Store embeddings in FAISS vector database
- Retrieve relevant chunks during chat
- If answer is unavailable in document, assistant clearly says so

## Part 3 — AI Agent with Tools

Implemented tools:

1. Web Search Tool
   - Uses DuckDuckGo Search

2. Calculator Tool
   - Handles mathematical expressions

The chatbot automatically decides when to use tools.

---

# Tech Stack

| Component | Technology |
|---|---|
| Backend | FastAPI |
| LLM | OpenAI GPT |
| Embeddings | OpenAI Embeddings |
| Vector Database | FAISS |
| RAG Framework | LangChain |
| Web Search | DuckDuckGo |
| Streaming | FastAPI StreamingResponse |

---

# Project Structure

```txt
ai-chatbot/
│
├── app/
│   ├── main.py
│   ├── config.py
│   │
│   ├── routes/
│   │   ├── chat.py
│   │   └── upload.py
│   │
│   ├── services/
│   │   ├── llm_service.py
│   │   ├── rag_service.py
│   │   ├── vector_store.py
│   │   ├── memory_service.py
│   │   └── agent_service.py
│   │
│   ├── tools/
│   │   ├── web_search.py
│   │   └── calculator.py
│   │
│   └── utils/
│       └── file_loader.py
│
├── uploads/
├── requirements.txt
├── .env
└── README.md
```

---

# Installation

## 1. Clone the Repository

```bash
git clone <your_repo_url>
cd ai-chatbot
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Requirements File

Create a `requirements.txt` file:

```txt
fastapi
uvicorn
python-multipart
openai
langchain
langchain-openai
langchain-community
faiss-cpu
pypdf
duckduckgo-search
tiktoken
python-dotenv
```

---

# Environment Variables

Create a `.env` file in the project root.

## `.env`

```env
OPENAI_API_KEY=your_openai_api_key
```

---

# Running the Application

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Server will run at:

```txt
http://127.0.0.1:8000
```

Swagger Documentation:

```txt
http://127.0.0.1:8000/docs
```

---

# API Endpoints

# 1. Upload Document

## Endpoint

```http
POST /upload
```

## Supported Files

- PDF
- TXT

## Example using Swagger UI

1. Open `/docs`
2. Select `/upload`
3. Upload file
4. Execute request

## Response

```json
{
  "message": "Document uploaded successfully"
}
```

---

# 2. Chat Endpoint

## Endpoint

```http
POST /chat
```

## Request Body

```json
{
  "session_id": "123",
  "message": "What is the document about?"
}
```

## Features

- Streaming response
- Maintains chat history
- Uses RAG retrieval
- Uses tools automatically

---

# How the System Works

# 1. Document Upload Flow

```txt
Upload File
    ↓
Load Document
    ↓
Split into Chunks
    ↓
Generate Embeddings
    ↓
Store in FAISS Vector DB
```

---

# 2. Chat Flow

```txt
User Question
    ↓
Retrieve Chat History
    ↓
Search Relevant Chunks from Vector DB
    ↓
Check if Tool is Needed
    ↓
Send Context + Tool Results to LLM
    ↓
Stream Final Response
```

---

# RAG Pipeline

The chatbot uses Retrieval-Augmented Generation (RAG).

## Steps

1. Convert uploaded documents into chunks
2. Generate embeddings for each chunk
3. Store embeddings in FAISS
4. Retrieve most relevant chunks during queries
5. Pass retrieved context to the LLM

This improves factual accuracy and allows the chatbot to answer questions based on uploaded documents.

---

# Tools

# 1. Web Search Tool

Uses DuckDuckGo Search API.

Example Queries:

- "Latest AI news"
- "Current weather in Delhi"
- "Today's stock market updates"

---

# 2. Calculator Tool

Performs basic calculations.

Example Queries:

- "Calculate 45 * 12"
- "100 / 4"

---

# Conversation Memory

Chat history is maintained using `session_id`.

Example:

```json
{
  "session_id": "user_1",
  "message": "Tell me about the uploaded document"
}
```

Subsequent requests with the same `session_id` continue the conversation context.

---

# Streaming Responses

The chatbot streams responses token-by-token using FastAPI `StreamingResponse`.

Benefits:

- Faster perceived response time
- Real-time AI response generation
- Better user experience

---

# Important Files Explanation

# `main.py`

Application entry point.

Registers routes and initializes FastAPI app.

---

# `upload.py`

Handles:

- File uploads
- Document loading
- Document processing

---

# `chat.py`

Handles:

- Chat endpoint
- Streaming responses
- RAG retrieval
- Tool calling
- Conversation memory

---

# `rag_service.py`

Responsible for:

- Chunking documents
- Retrieving relevant context

---

# `vector_store.py`

Responsible for:

- Creating FAISS vector database
- Similarity search

---

# `agent_service.py`

Responsible for deciding:

- When to use web search
- When to use calculator

---

# `llm_service.py`

Responsible for:

- OpenAI API calls
- Prompt creation
- Streaming LLM responses

---

# Example Questions to Test

## RAG Questions

- "What is this document about?"
- "Summarize the uploaded PDF"
- "What technologies are mentioned in the document?"

## Tool Questions

- "Calculate 45 * 23"
- "Latest AI news today"

## Conversational Questions

- "Can you explain that in simple words?"
- "Give me more details"

---

# Error Handling

The chatbot includes handling for:

- Invalid calculations
- Missing documents
- Empty vector database
- Unsupported files
- Missing API key

---

# Common Issue

## OpenAI API Key Error

If you get:

```txt
openai.OpenAIError: The api_key client option must be set
```

Make sure:

1. `.env` file exists
2. `OPENAI_API_KEY` is correctly set
3. `python-dotenv` is installed
4. Server restarted after changes

---

# Future Improvements

Possible production-level improvements:

- Redis for memory persistence
- Pinecone or ChromaDB vector database
- User authentication
- Source citations
- Async background processing
- LangGraph agents
- React/Angular frontend
- Multi-document support
- Hybrid search (BM25 + Vector Search)

---

# Why This Architecture?

This architecture was designed to be:

- Modular
- Easy to explain in interviews
- Beginner-friendly
- Scalable
- Clean and maintainable

It demonstrates:

- RAG implementation
- Tool calling
- Streaming responses
- Session memory
- Vector databases
- LLM integration

without unnecessary complexity.

---

# Author

Mudit Sinha

AI Engineer | Python | GenAI | LangChain | RAG | FastAPI
