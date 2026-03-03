# RAG Chatbot - PageIndex vs Traditional RAG

A chatbot application comparing two retrieval-augmented generation (RAG) approaches:
- **Traditional RAG**: Vector embeddings with FAISS and sentence transformers
- **PageIndex**: Advanced document understanding with PageIndex API

## Features

- Clean, professional chat interface
- Comparison of Traditional RAG vs PageIndex
- PDF document upload and processing
- Real time status tracking for document indexing
- Source citations with actual text chunks
- Configurable retrieval settings

## Tech Stack

- **Backend**: FastAPI
- **Frontend**: Streamlit
- **LLM**: Groq (Llama 3.3 70B)
- **Embeddings**: sentence-transformers/all-MiniLM-L6-v2
- **Vector Store**: FAISS
- **Document Processing**: PyPDF, LangChain
- **PageIndex**: PageIndex SDK

## Prerequisites

- Python 3.10+
- Groq API key
- PageIndex API key

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd pageindex-vs-rag
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
```

5. Edit `.env` and add your API keys:
```env
GROQ_API_KEY=your_groq_api_key_here
PAGEINDEX_API_KEY=your_pageindex_api_key_here
```

## Usage

### Running the Application

You need to run both the backend API and frontend UI:

**Terminal 1 - Backend API:**
```bash
uvicorn main:app --reload
```
The API will be available at `http://localhost:8000`

**Terminal 2 - Frontend UI:**
```bash
streamlit run streamlit_page.py
```
The UI will be available at `http://localhost:8501`

### Using the Chatbot

1. Upload a PDF document using the sidebar
2. Wait for both backends to finish processing (status indicators will show "Ready")
3. Select your preferred backend (Traditional RAG or PageIndex)
4. Ask questions about your document
5. View sources and citations for each answer

## Project Structure

```
pageindex-vs-rag/
├── src/
│   ├── config/
│   │   └── settings.py          # Configuration and environment variables
│   ├── handlers/
│   │   ├── rag_handler.py       # Traditional RAG logic
│   │   ├── pageindex_handler.py # PageIndex integration
│   │   └── query_handler.py     # Query routing
│   ├── services/
│   │   ├── llm_service.py       # Groq LLM integration
│   │   ├── embeddings_service.py # Embedding generation and FAISS
│   │   ├── pageindex_service.py # PageIndex API client
│   │   └── storage_service.py   # Document metadata storage
│   ├── models/
│   │   └── schemas.py           # Pydantic models
│   └── utils/
│       ├── pdf_utils.py         # PDF text extraction
│       ├── logging_utils.py     # Logging configuration
│       └── id_utils.py          # ID generation
├── tests/
│   └── test_groq_connection.py  # Connection tests
├── data/                        # Document storage
├── .storage/                    # FAISS indices and metadata
├── main.py                      # FastAPI application
├── streamlit_page.py           # Streamlit UI
├── requirements.txt            # Python dependencies
└── .env.example               # Environment variables template
```

## API Endpoints

- `GET /` - Service information
- `GET /health` - Health check
- `POST /documents/upload` - Upload and index a PDF document
- `GET /documents/{doc_id}/status` - Check document processing status
- `POST /query` - Query a document with selected backend

## Configuration

### Chunking Strategy

Traditional RAG uses `RecursiveCharacterTextSplitter`:
- **Chunk size**: 1024 characters
- **Chunk overlap**: 128 characters
- **Separators**: `["\n\n", "\n", " ", ""]`

### Retrieval Settings

- **Top-k**: 5 chunks retrieved per query
- **Embedding model**: sentence-transformers/all-MiniLM-L6-v2
- **Vector store**: FAISS with L2 distance

## Testing

Run connection tests:
```bash
python tests/test_groq_connection.py
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `GROQ_API_KEY` | Groq API key for LLM | Required |
| `PAGEINDEX_API_KEY` | PageIndex API key | Required |
| `LLM_MODEL` | Groq model name | llama-3.3-70b-versatile |
| `EMBEDDING_MODEL` | Embedding model name | text-embedding-3-small |
| `DATA_DIR` | Document storage directory | ./data |
| `STORAGE_DIR` | FAISS index storage | ./.storage |
| `PAGEINDEX_BASE_URL` | PageIndex API URL | https://api.pageindex.ai |

## Troubleshooting

### API Connection Issues
- Verify your API keys are correct in `.env`
- Check that both backend and frontend are running
- Ensure ports 8000 and 8501 are available

### Document Processing Fails
- Verify PDF is not corrupted or password-protected
- Check logs for specific error messages
- Ensure sufficient disk space for embeddings

### Import Errors
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Verify you're using Python 3.10 or higher


## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
