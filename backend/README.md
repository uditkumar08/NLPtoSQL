# Backend - The Brain of NLP to SQL

This folder contains all the FastAPI server code for each version.

## Structure

```
backend/
├── v1/              # Simple version
│   ├── main.py      # FastAPI server
│   ├── nlp_engine.py    # English → SQL converter
│   ├── database.py      # Database operations
│   └── requirements.txt  # Dependencies
│
├── v2/              # Intermediate version  
│   ├── main.py
│   ├── nlp_engine_v2.py  # Better NLP
│   ├── database.py
│   └── requirements.txt
│
└── v3/              # Advanced version
    ├── main.py
    ├── nlp_engine_v3.py  # Advanced NLP with JOINs
    ├── database.py
    └── requirements.txt
```

## What Each File Does

### main.py
- Creates the FastAPI web server
- Defines API endpoints (routes)
- Handles HTTP requests from the frontend
- Connects NLP engine to database
- Returns JSON responses

### nlp_engine.py (v1/v2/v3)
- Converts English questions to SQL
- The "brain" that understands user intent
- Uses pattern matching and regex
- Gets smarter in each version

### database.py
- Creates and initializes the database
- Executes SQL queries
- Returns results in JSON format
- Manages sample data

### requirements.txt
- Lists Python dependencies
- Used with: `pip install -r requirements.txt`
- Different for each version (v3 has more packages)

## Running the Backend

### Choose Your Version

**V1:**
```bash
cd backend/v1
pip install -r requirements.txt
python main.py
```

**V2:**
```bash
cd backend/v2
pip install -r requirements.txt
python main.py
```

**V3:**
```bash
cd backend/v3
pip install -r requirements.txt
python main.py
```

### What You Should See
```
✅ Database initialized at sample_data.db
🚀 Starting NLP to SQL V1 Server...

📍 Server: http://localhost:8000
📚 API Docs: http://localhost:8000/docs

Type 'Ctrl+C' to stop the server
```

## Testing the Backend

### Option 1: Use Browser
Open: `http://localhost:8000/docs`
- Interactive API documentation
- Try endpoints right in the browser!

### Option 2: Use curl (Terminal)
```bash
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"question": "Show me all users"}'
```

### Option 3: Use Frontend
Open the corresponding `frontend/vX/public/index.html` file

## API Endpoints

All versions have these endpoints:

```
GET /
  Returns: Welcome message

GET /health
  Returns: Server status

POST /query
  Input: {"question": "..."}
  Output: {
    "question": "...",
    "sql_query": "...",
    "results": [...],
    "count": 5
  }

GET /tables
  Returns: Available tables and columns

GET /examples
  Returns: Example questions you can ask
```

## Understanding the Code

### Flow: How a Question Becomes SQL

```python
# 1. User sends question via frontend
{"question": "Show me all users"}

# 2. main.py receives it in process_query()
@app.post("/query")
def process_query(request: QueryRequest):
    
    # 3. nlp_engine converts to SQL
    nlp_result = convert_to_sql(request.question)
    # Returns: {"sql_query": "SELECT * FROM users"}
    
    # 4. database executes the SQL
    db_result = execute_query(sql_query)
    # Returns: {"data": [...], "count": 5}
    
    # 5. main.py returns everything to frontend
    return QueryResponse(...)
```

## Database Files Created

### V1
- Location: `backend/v1/sample_data.db`
- Size: ~10KB
- Tables: users, products

### V2
- Location: `backend/v2/sample_data_v2.db`
- Size: ~15KB
- Tables: users, products (with more data)

### V3
- Location: `backend/v3/sample_data_v3.db`
- Size: ~20KB
- Tables: users, products, orders (with relationships)

## Modifying the Backend

### Add New Database Table
1. Edit `database.py`
2. Add `cursor.execute()` with CREATE TABLE
3. Add sample data with `executemany()`
4. Update `nlp_engine.py` to recognize new table

### Add New NLP Pattern
1. Edit `nlp_engine.py` or `nlp_engine_v2.py`
2. Add pattern to pattern matching logic
3. Test with new questions

### Change Database Port
Edit `main.py`:
```python
# Change this line:
uvicorn.run(app, host="0.0.0.0", port=8000)
# To:
uvicorn.run(app, host="0.0.0.0", port=8001)
```

## Dependencies Explained

### FastAPI
- Web framework for building APIs
- Handles HTTP requests
- Auto-generates API documentation

### Uvicorn  
- ASGI server
- Runs the FastAPI application
- Handles WebSocket and async

### Pydantic
- Data validation library
- Ensures requests have correct format
- Type checking for data

### SQLAlchemy
- SQL toolkit and ORM
- Helps with database operations
- (Not fully used in V1-V3 but available)

### NLTK
- Natural Language Toolkit
- For advanced NLP (V2, V3)
- Text processing and parsing

## Troubleshooting

### "Address already in use"
- Port 8000 is taken
- Change port in `main.py`
- Or close other app using port 8000

### "ModuleNotFoundError"
- Didn't install requirements.txt
- Run: `pip install -r requirements.txt`

### "Database is locked"
- Don't open database file in other apps
- Close any SQL editors or viewers

### "SyntaxError in nlp_engine"
- Check for typos in regex patterns
- Make sure quotes are balanced
- Run Python syntax checker

## Next Steps

1. **Understand the Flow**: Read main.py → nlp_engine.py → database.py
2. **Try the API**: Use the /docs endpoint to test
3. **Modify the Code**: Add new patterns, new tables
4. **Upgrade to V2**: When ready for more complexity
5. **Master V3**: For full power and understanding

---

**Keep the terminal running!** The backend needs to be active for the frontend to work.
