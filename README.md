# AI-Powered Semantic Product Search

## 1. Project Overview and Selected Task

This project implements **Task 2 – AI-Powered Semantic Product Search** as part of the AI Engineer Round 1 assignment.

The objective of this project is to build a backend service that allows users to search products based on **semantic meaning** instead of simple keyword matching. The system understands the intent of the user’s query and returns the most relevant products using vector similarity search.

The application is built using **FastAPI** and demonstrates how modern NLP techniques like embeddings and vector databases can be used for intelligent search systems.

---

## 2. Architecture Summary

The application follows a simple and modular architecture:

- **FastAPI** is used to expose REST APIs
- **SQLite** stores product metadata such as name, description, price, and category
- **SentenceTransformer** converts text into vector embeddings
- **FAISS** is used as an in-memory vector database for similarity search
- A small **query rewrite agent** improves vague search queries

### High-level flow:
1. Products are added to a SQL database.
2. Product descriptions are converted into embeddings and stored in FAISS.
3. User search queries are optionally rewritten to improve intent.
4. The query embedding is compared against stored vectors.
5. Matching products are returned in ranked order.

---

## 3. Setup Instructions

### Python Version
- Python **3.9 or higher** is required.
- The project was tested on **Python 3.13 (Windows)**.

---

### Environment Creation

Clone the repository and move into the project directory:

```bash
git clone <repository-url>
cd semantic-product-search
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment (Windows – Git Bash):

```bash
source venv/Scripts/activate
```

### Dependency Installation

Install all required dependencies using:

```bash
pip install -r requirements.txt
```

### How to Run the API

A setup script is provided to automate the setup and startup process. Run the following command from the project root:

```bash
bash setup.sh
```

This script performs:
- Virtual environment creation (if not already present)
- Dependency installation
- API startup using Uvicorn

Once the server is running, the API will be available at:

```
http://127.0.0.1:8000
```

Swagger UI for testing APIs:

```
http://127.0.0.1:8000/docs
```

### How to Test Endpoints (curl / Postman / Swagger)

**Health Check:**
```bash
curl http://127.0.0.1:8000/health
```

**Add Product:**
```bash
curl -X POST http://127.0.0.1:8000/product \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Student Laptop",
    "description": "Affordable laptop for students",
    "price": 40000,
    "category": "electronics"
  }'
```

**Search Products:**
```bash
curl "http://127.0.0.1:8000/search?query=cheap laptop"
```

All endpoints can also be tested easily using Swagger UI or Postman.

---

## 4. Optional Streamlit UI Setup

A Streamlit UI is not included in this implementation.

The focus of this assignment is backend functionality and semantic search logic. A frontend can be added in the future if required.

---

## 5. Environment Variables Explanation

This project does not require any mandatory environment variables.

All configurations are kept simple and local for ease of setup. Environment variables can be added later for production use cases such as external databases or API keys.

---

## 6. Notes and Assumptions

- SQLite is used for simplicity and local development.
- FAISS is used as an in-memory vector database.
- Vector embeddings are rebuilt automatically on application startup.
- The query rewrite agent is rule-based and acts as a placeholder for an LLM.
- No authentication or authorization is implemented.
- The project is intended as a technical demonstration, not a production-ready system.

