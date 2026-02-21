# Frontend - The Interface of NLP to SQL

This folder contains all the user interface code for each version.

## Structure

```
frontend/
├── v1/                      # Simple UI
│   ├── public/
│   │   └── index.html       # Complete HTML + CSS + JS
│   ├── src/                 # (Optional React components)
│   ├── package.json
│   └── README.md
│
├── v2/                      # Enhanced UI
│   ├── public/
│   │   └── index.html       # Improved version
│   ├── package.json
│   └── README.md
│
└── v3/                      # Professional UI
    ├── public/
    │   └── index.html       # Advanced version
    ├── package.json
    └── README.md
```

## How to Use Each Version

### V1: Simple Interface
1. Open: `frontend/v1/public/index.html` in your browser
2. Type a question (example: "Show me all users")
3. Click "Send"
4. See results!

### V2: Better Interface
1. Open: `frontend/v2/public/index.html` in your browser
2. Try: "How many users from New York?"
3. Explore the example buttons

### V3: Professional Interface
1. Open: `frontend/v3/public/index.html` in your browser
2. Try: "Total sales by city"
3. See syntax-highlighted SQL and info panels

## What's in index.html

Each `index.html` file contains:

### HTML (Structure)
```html
<input id="question" placeholder="...">
<button onclick="submitQuery()">Send</button>
<table id="resultsTable">...</table>
```

### CSS (Styling)
```css
body {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.btn {
    background: #667eea;
    padding: 12px 30px;
}
```

### JavaScript (Logic)
```javascript
function submitQuery() {
    const question = document.getElementById('question').value;
    
    fetch('http://localhost:8000/query', {
        method: 'POST',
        body: JSON.stringify({question: question})
    })
    .then(response => response.json())
    .then(data => displayResults(data));
}
```

## Frontend Components

### V1 Components
- Input field
- Send button
- Error messages
- Results table
- Example suggestions
- SQL display

### V2 Components (Added)
- Feature highlight boxes
- Better example selection
- Improved color scheme
- Enhanced styling

### V3 Components (Added)
- Info panels with statistics
- Professional SQL editor with syntax highlighting
- Advanced grid layouts
- Multiple feature badges
- Result count display

## How Frontend Communicates with Backend

```
Browser (Frontend)
    ↓
JavaScript fetch() API
    ↓
HTTP POST to http://localhost:8000/query
    ↓
FastAPI Server (Backend)
    ↓ (processes)
    ↓
HTTP Response with JSON
    ↓
JavaScript displays results
    ↓
User sees table with data
```

## Example Flow

### V1 Example
```
User types: "Show me all users"
    ↓
JavaScript sends: 
{
  "method": "POST",
  "url": "http://localhost:8000/query",
  "data": {"question": "Show me all users"}
}
    ↓
Backend returns:
{
  "sql_query": "SELECT * FROM users",
  "results": [...],
  "count": 3
}
    ↓
Frontend displays table with 3 user rows
```

### V3 Example
```
User types: "Total sales by city"
    ↓
Backend generates:
"SELECT city, SUM(total_price) FROM orders GROUP BY city"
    ↓
Returns complex results with aggregations
    ↓
Frontend shows professional SQL display
         + info panels
         + syntax-highlighted code
         + detailed table
```

## Testing the Frontend

### Test 1: Simple Display
1. Open index.html
2. Browser should display the interface
3. You should see text input and button

### Test 2: Connect to Backend
1. Backend must be running!
2. Type a test question
3. Click Send
4. Should see SQL query displayed
5. Should see results in table

### Test 3: Error Handling
1. Type gibberish: "xyz abc 123"
2. Click Send
3. Should see error message (not crash)

## Customizing the Frontend

### Change Colors

**V1:** Edit the `<style>` section
```css
body {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    /* Change these hex colors */
}

.btn {
    background: #667eea;  /* Button color */
}
```

### Add More Examples

```html
<div class="example-item" onclick="runExample('Your question here')">
    "Your question here"
</div>
```

### Change Styling

- Font: `font-family:`
- Colors: hex values like `#667eea`
- Size: `font-size:`, `padding:`, `width:`
- Shadows: `box-shadow:`

## Frontend Only Requirements

The frontend (HTML/CSS/JavaScript) needs:
- A web browser (Chrome, Firefox, Safari, Edge)
- No Python installation needed!
- Backend must be running

## Browser Compatibility

| Browser | V1 | V2 | V3 | Notes |
|---------|----|----|-----|-------|
| Chrome | ✅ | ✅ | ✅ | Best experience |
| Firefox | ✅ | ✅ | ✅ | Works well |
| Safari | ✅ | ✅ | ✅ | Works well |
| Edge | ✅ | ✅ | ✅ | Works well |
| IE 11 | ❌ | ❌ | ❌ | Too old |

## JavaScript Functions in Frontend

### Main Functions

```javascript
submitQuery()           // Send question to backend
displayResults(data)    // Show results in table
showError(message)      // Show error message
showLoading()          // Show "processing..." message
runExample(question)   // Use example question
```

### Helper Functions

```javascript
// Currently internal functions that could be extended
buildTable()
formatValue()
clearResults()
```

## Adding React (Optional)

If you want full React components instead of vanilla HTML:

```bash
cd frontend/v1
npm install
npm start
```

This will use the package.json to set up a React dev server.

### Basic React Component

```javascript
function QueryForm() {
    const [question, setQuestion] = useState('');
    const [results, setResults] = useState(null);
    
    const handleSubmit = async () => {
        const response = await fetch('http://localhost:8000/query', {
            method: 'POST',
            body: JSON.stringify({question})
        });
        const data = await response.json();
        setResults(data);
    };
    
    return (
        <input value={question} onChange={e => setQuestion(e.target.value)} />
        <button onClick={handleSubmit}>Send</button>
        {results && <ResultsTable data={results} />}
    );
}
```

## Troubleshooting Frontend

### "Cannot connect to server"
- Check backend is running
- Check http://localhost:8000 works in browser
- Check API_URL in JavaScript

### "CORS error"
- Normal - Shows that frontend tried to reach backend
- Backend is handling it correctly
- If backend stops responding, check terminal

### "No results displayed"
- Check browser console (F12)
- Check that the question is valid
- Try one of the example questions

### "Buttons don't work"
- Refresh page (Ctrl+R)
- Check JavaScript console for errors (F12 → Console)
- Make sure backend is running

### "Strange styling"
- Clear browser cache
- Try full screen refresh (Ctrl+Shift+R)
- Try different browser

## Performance Tips

### For Better User Experience
1. Use V1 for learning - fastest
2. Use V2 for production - good balance
3. Use V3 for complex queries - more processing

### Optimization Ideas
- Add loading spinner (V3 has basic version)
- Add result pagination for large datasets
- Add query history
- Add favorites
- Add dark mode

## Extending the Frontend

### Add Features
1. Query history
2. Save favorite queries
3. Export results to CSV
4. Copy SQL to clipboard
5. Query suggestions

### Example: Copy SQL Button
```javascript
function copySql() {
    const sql = document.getElementById('sqlCode').textContent;
    navigator.clipboard.writeText(sql);
    alert('Copied to clipboard!');
}
```

## Next Steps

1. **Try V1**: Get familiar with interface
2. **Understand JavaScript**: Read the fetch() calls
3. **Try V2**: See the improvements
4. **Go V3**: Experience the power
5. **Customize**: Add your own features

---

**Remember**: Frontend can't work without Backend!
Make sure your backend is running before opening the HTML file.
