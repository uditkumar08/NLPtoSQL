# Architecture Overview

Understanding how NLP to SQL works

## System Architecture

```
┌──────────────────────────────────────────────────────┐
│                   USER (Browser)                      │
│         Asks question in English                      │
│        "Show me users from New York"                  │
└────────────────────┬─────────────────────────────────┘
                     │
                     ↓ HTTP POST /query
┌──────────────────────────────────────────────────────┐
│              FastAPI Server (Backend)                 │
│                                                       │
│  1. main.py → Receives the request                   │
│  2. nlp_engine.py → Converts to SQL                  │
│  3. database.py → Executes query                     │
│  4. Sends back results                               │
└────────────────────┬─────────────────────────────────┘
                     │
                     ↓ HTTP Response (JSON)
┌──────────────────────────────────────────────────────┐
│             Browser displays results                  │
│                                                       │
│  SQL Query: SELECT * FROM users WHERE city = ...    │
│  Results: [John, Mike, Sarah, ...]                  │
└──────────────────────────────────────────────────────┘
```

## Data Flow (Detailed)

### Step 1: Frontend → Backend
```
Browser sends:
{
  "question": "Show me users from New York"
}
```

### Step 2: NLP Engine Processing
```
nlp_engine.py:
- Input: "Show me users from New York"
- Extract: table = "users", condition = "city = 'New York'"
- Output: "SELECT * FROM users WHERE city = 'New York'"
```

### Step 3: Database Execution
```
database.py:
- Input: "SELECT * FROM users WHERE city = 'New York'"
- Query SQLite database
- Output: [
    {id: 1, name: 'John', city: 'New York', age: 28},
    {id: 3, name: 'Mike', city: 'New York', age: 25},
    ...
  ]
```

### Step 4: Backend → Frontend
```
FastAPI returns:
{
  "question": "Show me users from New York",
  "sql_query": "SELECT * FROM users WHERE city = 'New York'",
  "results": [...],
  "count": 5
}
```

## File Structure Explained

```
NLPtoSQL/
├── README.md                          # Main documentation
│
├── backend/                           # The Brain
│   ├── v1/                           # Simple version
│   │   ├── main.py                   # FastAPI application
│   │   ├── nlp_engine.py             # English → SQL converter
│   │   ├── database.py               # Database operations
│   │   └── requirements.txt           # Python dependencies
│   │
│   ├── v2/                           # Intermediate version
│   │   ├── main.py
│   │   ├── nlp_engine_v2.py          # Better NLP logic
│   │   ├── database.py
│   │   └── requirements.txt
│   │
│   └── v3/                           # Advanced version
│       ├── main.py
│       ├── nlp_engine_v3.py          # Advanced NLP logic
│       ├── database.py
│       └── requirements.txt
│
├── frontend/                          # The Interface
│   ├── v1/                           # Simple UI
│   │   ├── public/index.html         # HTML + CSS + JavaScript
│   │   ├── package.json
│   │   └── README.md
│   │
│   ├── v2/                           # Better UI
│   │   ├── public/index.html         # Enhanced version
│   │   ├── package.json
│   │   └── README.md
│   │
│   └── v3/                           # Professional UI
│       ├── public/index.html         # Advanced features
│       ├── package.json
│       └── README.md
│
└── docs/                              # Documentation
    ├── QUICKSTART.md                 # Quick setup guide
    ├── ARCHITECTURE.md               # This file
    └── setup_guide.md
```

## Technology Stack

### Backend
- **FastAPI** - Web server framework
  - Handles HTTP requests
  - CORS enabled for browser requests
  - Auto-generates API documentation

- **Python** - Programming language
  - NLP processing
  - SQL generation
  - String parsing and regex

- **SQLite** - Database
  - Sample data storage
  - Easy to setup and modify
  - Perfect for learning

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling
- **JavaScript** - Interactivity
  - Fetch API for HTTP requests
  - DOM manipulation
  - Event handling

## Version Progression

```
V1: Basic
├─ Input: Simple questions
├─ Processing: Keyword matching
├─ Output: Basic SELECT queries
└─ Example: "Show me all users"

V2: Intermediate
├─ Input: Questions with conditions
├─ Processing: Pattern matching + regex
├─ Output: SELECT with WHERE, COUNT, SUM
└─ Example: "How many users from New York?"

V3: Advanced
├─ Input: Complex multi-table questions
├─ Processing: Advanced NLP + relationships
├─ Output: SELECT with JOINS, GROUP BY, aggregates
└─ Example: "Total sales by city"
```

## How NLP Works (Simplified)

### V1: Simple Keyword Matching
```python
if "user" in question.lower():
    table = "users"
sql = f"SELECT * FROM {table}"
```

### V2: Pattern Recognition
```python
# Look for patterns like "column OPERATOR value"
# "price > 100" → "price > 100"
# "city is New York" → "city = 'New York'"

pattern = r'city[\\s]+(is|equals)[\\s]+(\w+)'
matches = re.findall(pattern, question.lower())
# matches = [('is', 'newyork')]
# condition = "city = 'New York'"
sql = f"SELECT * FROM {table} WHERE {condition}"
```

### V3: Relationship Understanding
```python
# Understand which tables connect
# "orders" and "users" connect via user_id
# Generate: SELECT * FROM orders 
#           INNER JOIN users ON orders.user_id = users.id
# 
# Understand aggregation requests:
# "total sales by city" →
# SELECT city, SUM(total_price) FROM orders GROUP BY city
```

## Database Example (V1)

```
USERS Table:
┌─────┬──────────┬───────────┬──────┬──────────────────┐
│ id  │ name     │ city      │ age  │ email            │
├─────┼──────────┼───────────┼──────┼──────────────────┤
│ 1   │ John     │ New York  │ 28   │ john@example.com │
│ 2   │ Alice    │ Los Angel │ 34   │ alice@example... │
│ 3   │ Mike     │ New York  │ 25   │ mike@example.com │
└─────┴──────────┴───────────┴──────┴──────────────────┘

PRODUCTS Table:
┌─────┬──────────┬────────┬──────────────┐
│ id  │ name     │ price  │ category     │
├─────┼──────────┼────────┼──────────────┤
│ 1   │ Laptop   │ 799.99 │ Electronics  │
│ 2   │ Phone    │ 499.99 │ Electronics  │
└─────┴──────────┴────────┴──────────────┘
```

## Database Example (V3)

```
ORDERS Table (connects users and products):
┌─────┬──────────┬────────────┬──────────┬──────────────┐
│ id  │ user_id  │ product_id │ quantity │ total_price  │
├─────┼──────────┼────────────┼──────────┼──────────────┤
│ 1   │ 1        │ 1          │ 1        │ 799.99       │
│ 2   │ 2        │ 2          │ 2        │ 999.98       │
└─────┴──────────┴────────────┴──────────┴──────────────┘

Relationship Diagram:
    USERS ←─── user_id ───→ ORDERS ←─── product_id ───→ PRODUCTS
```

## API Endpoints

### All Versions
- `GET /` - Welcome message
- `GET /health` - Server status
- `POST /query` - Convert and execute query
- `GET /tables` - Available tables info
- `GET /examples` - Example questions

### Request Format
```json
POST /query
{
  "question": "Your question here"
}
```

### Response Format
```json
{
  "question": "Show me all users",
  "sql_query": "SELECT * FROM users",
  "results": [
    {"id": 1, "name": "John", "city": "New York", ...},
    ...
  ],
  "count": 5
}
```

## Error Handling

### Validation
1. Check if question is not empty
2. Check if table is recognized
3. Check if SQL is safe (no DELETE, UPDATE, DROP)

### Error Response
```json
{
  "detail": "Could not understand. Try: 'Show me all users'"
}
```

## Extending the Project

### Add New Table
Edit `database.py`:
```python
cursor.execute('''
    CREATE TABLE orders (
        id INTEGER PRIMARY KEY,
        user_id INTEGER,
        product_id INTEGER,
        ...
    )
''')
```

### Add New NLP Rules
Edit `nlp_engine.py`:
```python
# Add new pattern
new_pattern = r'your_pattern_here'
matches = re.findall(new_pattern, question)
```

### Improve UI
Edit `frontend/v*/public/index.html`:
- Add more CSS styling
- Add visualization libraries
- Add charts/graphs

## Performance Considerations

### V1
- Fast: Simple keyword matching
- Memory: Very low
- Suitable for: Learning, small datasets

### V2
- Faster: Pattern matching with regex
- Memory: Low
- Suitable for: Real datasets, production

### V3
- Fast: Optimized joins and grouping
- Memory: Low to Medium
- Suitable for: Complex queries, analytics

## Security Notes

- ✅ Only SELECT queries allowed
- ✅ No DELETE, UPDATE, DROP
- ✅ SQL injection prevention (parameterized queries coming in V4)
- ⚠️ Currently trusts all inputs
- 📋 TODO: Add user authentication
- 📋 TODO: Add query rate limiting

---

This architecture is designed to be:
- **Simple** - Easy to understand
- **Extensible** - Easy to add features
- **Safe** - Prevents data modification
- **Educational** - Clear learning path from V1 → V3
