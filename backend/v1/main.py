"""
V1 - Simple FastAPI Server
The main server that connects everything together.
Think of it as the waiter in a restaurant:
- You (browser) tell it what you want
- It goes to the kitchen (NLP engine)
- Gets the result (SQL)
- Runs it on the database
- Brings back your answer
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
import os

# Import our custom modules
from database import init_database, execute_query
from nlp_engine import convert_to_sql

# Create FastAPI app
app = FastAPI(
    title="NLP to SQL - V1 (Simple)",
    description="Convert English questions to SQL queries",
    version="1.0.0"
)

# Enable CORS to allow requests from React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Define request/response models
class QueryRequest(BaseModel):
    """What the user sends to us"""
    question: str


class QueryResponse(BaseModel):
    """What we send back to the user"""
    question: str
    sql_query: str
    results: List[Dict[str, Any]]
    count: int


# Initialize database on startup
@app.on_event("startup")
def startup_event():
    """Run this when the server starts"""
    database_path = "sample_data.db"
    
    # Only initialize if database doesn't exist
    if not os.path.exists(database_path):
        init_database()
        print("✅ Database ready!")


@app.get("/")
def read_root():
    """
    Welcome endpoint - explains what this is
    Visit http://localhost:8000 to see this
    """
    return {
        "message": "🎉 Welcome to NLP to SQL V1!",
        "instructions": "Use POST /query endpoint with your question",
        "example": {"question": "Show me all users"},
        "docs": "Visit http://localhost:8000/docs for full API documentation"
    }


@app.get("/health")
def health_check():
    """Check if server is running"""
    return {"status": "✅ Server is running!"}


@app.post("/query")
def process_query(request: QueryRequest) -> QueryResponse:
    """
    Main endpoint: Convert English to SQL and execute
    
    Args:
        request: Contains the user's question
    
    Returns:
        QueryResponse: Contains SQL, results, and metadata
    
    Example:
        POST /query
        {"question": "Show me all users"}
        
        Response:
        {
            "question": "Show me all users",
            "sql_query": "SELECT * FROM users",
            "results": [...]
        }
    """
    
    # Step 1: Convert English to SQL
    nlp_result = convert_to_sql(request.question)
    
    if not nlp_result['success']:
        raise HTTPException(status_code=400, detail=nlp_result['error'])
    
    sql_query = nlp_result['sql_query']
    
    # Step 2: Execute the SQL query
    db_result = execute_query(sql_query)
    
    if not db_result['success']:
        raise HTTPException(status_code=400, detail=db_result['error'])
    
    # Step 3: Return everything nicely formatted
    return QueryResponse(
        question=request.question,
        sql_query=sql_query,
        results=db_result['data'],
        count=db_result['count']
    )


@app.get("/tables")
def get_tables_info():
    """
    Get information about available tables
    Helps the frontend know what data we have
    """
    return {
        "tables": [
            {
                "name": "users",
                "description": "Customer information",
                "columns": ["id", "name", "city", "age", "email"]
            },
            {
                "name": "products",
                "description": "Product information",
                "columns": ["id", "name", "price", "category"]
            }
        ]
    }


@app.get("/examples")
def get_examples():
    """
    Show example questions the user can ask
    Helps non-tech users understand what to ask
    """
    return {
        "examples": [
            "Show me all users",
            "Get all products",
            "List products",
            "Show me users",
        ]
    }


# Run this server with: uvicorn main.py --reload
if __name__ == "__main__":
    import uvicorn
    
    print("""
    🚀 Starting NLP to SQL V1 Server...
    
    📍 Server: http://localhost:8000
    📚 API Docs: http://localhost:8000/docs
    
    Type 'Ctrl+C' to stop the server
    """)
    
    uvicorn.run(app, host="0.0.0.0", port=8000)
