# Frontend V1 - Simple User Interface

This is the frontend for V1 - a simple, easy-to-use interface for non-tech users.

## Setup

```bash
cd frontend/v1

# If using HTML version (recommended for beginners)
# Just open public/index.html in your browser

# Or if you want to use React:
npm install
npm start
```

## How to Use

1. Open the page in your browser
2. Type a question like "Show me all users"
3. Click Send
4. See the SQL query and results!

## Example Questions

- "Show me all users"
- "Get all products"
- "List users"

## Current Limitations (V1)

- Only basic SELECT queries
- Can't filter data (WHERE clauses are in V2)
- Can't count or aggregate (that's in V2)

## Features Coming in V2

- WHERE clauses for filtering
- Counting data (COUNT)
- Summing values (SUM)
- Better understanding of complex questions

---

File Structure:
```
v1/
├── public/
│   └── index.html     # Main HTML file with all the code
├── src/               # (Optional React components)
└── package.json       # For React dependencies
```
