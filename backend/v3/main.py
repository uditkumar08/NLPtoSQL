"""
V3 - Advanced FastAPI Server
Full-featured with joins, aggregations, and complex queries
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
import os

from database import init_database, execute_query
from nlp_engine_v3 import convert_to_sql

app = FastAPI(
    title=\"NLP to SQL - V3 (Advanced)\",
    description=\"Convert English to advanced SQL with joins and aggregations\",
    version=\"3.0.0\"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[\"*\"],
    allow_credentials=True,
    allow_methods=[\"*\"],
    allow_headers=[\"*\"],
)


class QueryRequest(BaseModel):
    question: str


class QueryResponse(BaseModel):
    question: str
    sql_query: str
    results: List[Dict[str, Any]]
    count: int


@app.on_event(\"startup\")
def startup_event():
    \"\"\"Initialize database on startup\"\"\"
    database_path = \"sample_data_v3.db\"
    
    if not os.path.exists(database_path):
        init_database()
        print(\"✅ Database V3 ready!\")


@app.get(\"/\")
def read_root():
    \"\"\"Welcome endpoint\"\"\"
    return {
        \"message\": \"⚡ Welcome to NLP to SQL V3 (Advanced)!\",
        \"features\": [
            \"JOINS between tables\",
            \"Complex aggregations (COUNT, SUM, AVG, MAX, MIN)\",
            \"GROUP BY clauses\",
            \"Multiple WHERE conditions\",
        ],
        \"example_questions\": [
            \"Total sales by city\",
            \"How many orders from each product?\",
            \"Orders with products over 100\",
            \"Show me all orders with customer names\",
        ],
        \"docs\": \"Visit http://localhost:8000/docs for full API documentation\"
    }


@app.get(\"/health\")
def health_check():
    \"\"\"Check if server is running\"\"\"
    return {\"status\": \"✅ Server is running!\"}


@app.post(\"/query\")
def process_query(request: QueryRequest) -> QueryResponse:
    \"\"\"
    Convert English to advanced SQL and execute
    
    V3 now understands:
    - JOINS between tables
    - Complex aggregations
    - GROUP BY
    - ORDER BY
    - Multiple conditions
    \"\"\"
    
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


@app.get(\"/tables\")
def get_tables_info():
    \"\"\"Get available tables and their relationships\"\"\"
    return {
        \"tables\": [
            {
                \"name\": \"users\",
                \"columns\": [\"id\", \"name\", \"city\", \"age\", \"email\"]
            },
            {
                \"name\": \"products\",
                \"columns\": [\"id\", \"name\", \"price\", \"category\", \"stock\"]
            },
            {
                \"name\": \"orders\",
                \"columns\": [\"id\", \"user_id\", \"product_id\", \"quantity\", \"total_price\", \"order_date\"],
                \"relationships\": [
                    \"user_id connects to users.id\",
                    \"product_id connects to products.id\"
                ]
            }
        ]
    }


@app.get(\"/examples\")
def get_examples():
    \"\"\"Show example questions\"\"\"
    return {
        \"examples\": [
            \"Show me all orders\",
            \"Total sales by city\",
            \"How many orders from each product?\",
            \"Orders over 500 dollars\",
            \"Products in electronics category\",
            \"Users from New York with their orders\",
        ]
    }


if __name__ == \"__main__\":
    import uvicorn
    
    print(\"\"\"
    ⚡ Starting NLP to SQL V3 Server...
    
    📍 Server: http://localhost:8000
    📚 API Docs: http://localhost:8000/docs
    
    V3 Advanced Features:
    ✅ JOINS (multiple tables)
    ✅ Aggregations (COUNT, SUM, AVG, MAX, MIN)
    ✅ GROUP BY
    ✅ Complex WHERE conditions
    ✅ ORDER BY
    \"\"\")
    
    uvicorn.run(app, host=\"0.0.0.0\", port=8000)
