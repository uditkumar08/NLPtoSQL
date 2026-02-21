"""
V2 - Improved FastAPI Server
Builds on V1 with better NLP understanding
- Handles WHERE clauses
- Understands filtering
- Can count and aggregate
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
import os

from database import init_database, execute_query
from nlp_engine_v2 import convert_to_sql

app = FastAPI(
    title="NLP to SQL - V2 (Intermediate)",
    description="Convert English to SQL with WHERE, COUNT, and filtering",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QueryRequest(BaseModel):
    question: str


class QueryResponse(BaseModel):
    question: str
    sql_query: str
    results: List[Dict[str, Any]]
    count: int


@app.on_event("startup")
def startup_event():
    """Initialize database on startup"""
    database_path = "sample_data_v2.db"
    
    if not os.path.exists(database_path):
        init_database()
        print("✅ Database V2 ready!")


@app.get("/")
def read_root():
    """Welcome endpoint"""
    return {
        "message": "🚀 Welcome to NLP to SQL V2 (Intermediate)!",
        "features": [
            "WHERE clauses (filtering)",
            "Aggregate functions (COUNT, SUM, AVG)",
            "Multiple conditions",
        ],
        "example_questions": [
            "Show me users from New York",
            "How many products are over 100 dollars?",
            "Users older than 30",
        ],
        "docs": "Visit http://localhost:8000/docs for full API documentation"
    }


@app.get("/health")
def health_check():
    """Check if server is running"""
    return {"status": "✅ Server is running!"}


@app.post("/query")
def process_query(request: QueryRequest) -> QueryResponse:
    """
    Convert English to SQL and execute
    
    V2 now understands:
    - WHERE conditions
    - Filtering
    - Counting/Aggregates
    """
    
    nlp_result = convert_to_sql(request.question)
    
    if not nlp_result['success']:
        raise HTTPException(status_code=400, detail=nlp_result['error'])
    
    sql_query = nlp_result['sql_query']
    
    db_result = execute_query(sql_query)
    
    if not db_result['success']:
        raise HTTPException(status_code=400, detail=db_result['error'])
    
    return QueryResponse(
        question=request.question,
        sql_query=sql_query,
        results=db_result['data'],
        count=db_result['count']
    )


@app.get("/tables")
def get_tables_info():
    """Get available tables and columns"""
    return {
        "tables": [
            {
                "name": "users",
                "columns": ["id", "name", "city", "age", "email"]
            },
            {
                "name": "products",
                "columns": ["id", "name", "price", "category", "stock"]
            }
        ]
    }


@app.get("/examples")
def get_examples():
    """Show example questions"""
    return {
        "examples": [
            "Show me all users",
            "How many users are there?",
            "Users from New York",
            "Products under 100 dollars",
            "Users older than 30",
            "How many products in stock?",
            "Show me electronics",
        ]
    }


if __name__ == "__main__":
    import uvicorn
    
    print("""
    🚀 Starting NLP to SQL V2 Server...
    
    📍 Server: http://localhost:8000
    📚 API Docs: http://localhost:8000/docs
    
    V2 Features:
    ✅ WHERE clauses (filtering)
    ✅ COUNT/SUM/AVG (aggregates)
    ✅ Multiple conditions
    """)
    
    uvicorn.run(app, host="0.0.0.0", port=8000)
