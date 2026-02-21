# Complete Setup Guide

Detailed setup instructions for different skill levels.

## Prerequisites Checklist

- [ ] Python 3.8 or higher installed
- [ ] A text editor or IDE (VS Code, PyCharm, etc.)
- [ ] A modern web browser
- [ ] Terminal/Command Prompt access
- [ ] Internet connection (for pip installations)

## Installation Steps

### 1. Check Python Installation

Open Terminal/Command Prompt and run:

```bash
python --version
```

Expected output: `Python 3.8.0` or higher

If not installed, download from https://www.python.org/downloads/

### 2. Clone or Download Project

Navigate to your desired directory:

```bash
cd path/where/you/want/project
```

(Already done if you're reading this!)

### 3. Create Python Virtual Environment (Recommended)

This keeps dependencies separate:

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### 4. Choose Your Version

## Scenario A: Start with V1 (Absolute Beginner)

### Backend Setup
```bash
cd backend/v1
pip install -r requirements.txt
```

Expected packages:
- fastapi
- uvicorn
- pydantic

Run the server:
```bash
python main.py
```

You should see:
```
✅ Database initialized at sample_data.db
🚀 Starting NLP to SQL V1 Server...

📍 Server: http://localhost:8000
📚 API Docs: http://localhost:8000/docs
```

The server is now running!

### Frontend Setup
1. Open your file explorer
2. Navigate to: `frontend/v1/public/`
3. Right-click `index.html`
4. Select "Open with" → Your browser
5. Start typing questions!

### Testing V1
Try these questions:
- "Show me all users"
- "Get all products"  
- "List users"

---

## Scenario B: Move to V2 (Intermediate)

Once V1 works, try V2:

### Backend Setup
```bash
# Stop V1 backend (Ctrl+C in terminal)
cd backend/v2
pip install -r requirements.txt
python main.py
```

### Frontend Setup
Open: `frontend/v2/public/index.html` in your browser

### Testing V2
Try these questions:
- "How many users are there?"
- "Show me users from New York"
- "Products under 100 dollars"
- "Users older than 30"

---

## Scenario C: Go to V3 (Advanced)

Once V2 works, try the full power:

### Backend Setup
```bash
# Stop V2 backend (Ctrl+C in terminal)
cd backend/v3
pip install -r requirements.txt
python main.py
```

### Frontend Setup
Open: `frontend/v3/public/index.html` in your browser

### Testing V3
Try these questions:
- "Total sales by city"
- "How many orders from each product?"
- "Orders over 500 dollars"
- "Show me all orders with customer names"

---

## Troubleshooting

### Problem: "python: command not found" or "python is not recognized"

**Solution:**
- Make sure Python is installed
- Use `python3` instead of `python` on Mac/Linux
- Add Python to PATH (Windows users, reinstall Python and check "Add to PATH")

### Problem: "pip: command not found"

**Solution:**
```bash
python -m pip install --upgrade pip
```

Then try again:
```bash
python -m pip install -r requirements.txt
```

### Problem: "Address already in use" or "Port 8000 in use"

**Solution 1:** Stop other process using port 8000
```bash
# Check what's using port 8000
lsof -i :8000  # Mac/Linux

# On Windows, use Task Manager to find the process
```

**Solution 2:** Use different port
```python
# Edit main.py in the backend directory
# Change: uvicorn.run(app, host="0.0.0.0", port=8000)
# To:     uvicorn.run(app, host="0.0.0.0", port=8001)
```

Then in the frontend, update API_URL:
```javascript
const API_URL = 'http://localhost:8001';
```

### Problem: CORS Error in Browser console

This is actually okay! The error shows that the frontend is trying to reach the backend, which is correct. Make sure:
1. Backend is running (you should see the server output)
2. You're on `http://localhost:8000` (not `file://`)
3. Database was created (check for `sample_data.db` or `sample_data_v2.db`)

### Problem: "Could not find database"

**Solution:**
The database auto-creates on first run. If it doesn't:
```bash
cd backend/v1  # (or v2, v3)
python database.py
```

This manually creates the database with sample data.

### Problem: Browser shows blank page / 404

**Solution:**
- Make sure you're opening the HTML file directly in browser
- Right-click HTML file → "Copy Path"
- In browser address bar: `file://PASTE_PATH_HERE`
- Or: drag and drop the HTML file into browser

### Problem: Errors about missing modules

**Solution:**
Make sure you're in the right directory when installing:
```bash
cd backend/v1
pip install -r requirements.txt
```

Check what was installed:
```bash
pip list
```

### Problem: Can't click buttons or enter text in frontend

**Solution:**
- Try refreshing the page (Ctrl+R or Cmd+R)
- Clear browser cache (Ctrl+Shift+Delete)
- Try a different browser
- Check browser console for JavaScript errors (F12)

---

## Verification Steps

### Verify Backend is Running
1. Open browser
2. Go to: `http://localhost:8000`
3. Should see a welcome JSON message

### Verify Frontend Can Connect
1. Open the HTML file in browser
2. Try typing a question
3. Click "Send"
4. Should see result (or error message if query fails)

### Verify Database
1. Check for database file:
   - V1: `backend/v1/sample_data.db`
   - V2: `backend/v2/sample_data_v2.db`
   - V3: `backend/v3/sample_data_v3.db`

2. Verify it has data (optional - more advanced):
```bash
# Install sqlite3 if needed
pip install sqlite3

# View tables
sqlite3 backend/v1/sample_data.db
> .tables
# Should list: products, users
```

---

## Next Steps After Setup

1. **Start Small**: Begin with V1 and understand the basics
2. **Explore Code**: Read the main.py and nlp_engine.py files
3. **Try More Questions**: Experiment with what works and what doesn't
4. **Modify Data**: Edit database.py to add your own sample data
5. **Move to V2**: When you're comfortable with V1
6. **Go to V3**: When you understand V1 and V2

---

## File Locations Quick Reference

```
Windows:
C:\Users\YourName\OneDrive\Desktop\company\NLPtoSQL\

Mac:
/Users/YourName/Desktop/NLPtoSQL/

Linux:
/home/yourname/Desktop/NLPtoSQL/
```

---

## Getting Help

1. **Read the README.md** - Main project documentation
2. **Check examples** - Use the example questions provided
3. **Read the code comments** - Each file has helpful comments
4. **Check backend logs** - Terminal where you ran `python main.py` shows errors
5. **Check browser console** - F12 → Console tab shows JavaScript errors

---

## Ready?

Start with V1! Run these commands:

```bash
# Terminal 1: Start backend
cd backend/v1
pip install -r requirements.txt
python main.py

# Terminal 2 or Browser: Open frontend
# Navigate to: frontend/v1/public/index.html
# And open in your browser
```

That's it! You're ready to ask questions in English and get SQL results! 🎉
