# 🚀 Quick Start Guide

Get NLP to SQL running in 5 minutes!

## Prerequisites

Make sure you have:
- Python 3.8+ installed
- A web browser (Chrome, Firefox, Safari, Edge)
- Terminal/Command Prompt access

## Step 1: Start the Backend (FastAPI Server)

### For V1:
```bash
cd backend/v1
pip install -r requirements.txt
python main.py
```

You should see:
```
🚀 Starting NLP to SQL V1 Server...
📍 Server: http://localhost:8000
```

### For V2:
```bash
cd backend/v2
pip install -r requirements.txt
python main.py
```

### For V3:
```bash
cd backend/v3
pip install -r requirements.txt
python main.py
```

**Leave this running!** Don't close the terminal.

## Step 2: Open the Frontend

Open your browser and go to:
- **V1**: `frontend/v1/public/index.html`
- **V2**: `frontend/v2/public/index.html`
- **V3**: `frontend/v3/public/index.html`

Or use: `File → Open File` in your browser

## Step 3: Try It!

### V1 Example:
```
Type: "Show me all users"
Click: Send
See: All users in a table
```

### V2 Example:
```
Type: "How many users from New York?"
Click: Send
See: The count of users from New York
```

### V3 Example:
```
Type: "Total sales by city"
Click: Send
See: Revenue breakdown by city
```

## Troubleshooting

### "Cannot connect to server"
- Make sure backend is running (step 1)
- Check that you're on `http://localhost:8000`
- Try a different port if 8000 is busy

### CORS error in browser console
- This is normal - the frontend talks to backend
- Make sure backend is running

### "Could not understand your question"
- Try the examples provided in the UI
- Check the README for what queries are supported in each version

## What's Next?

- Read the main [README.md](../README.md) for detailed explanations
- Explore different versions to see progression
- Modify the database to use your own data
- Try different questions to see what works!

## Need Help?

Each version folder has its own README with more details:
- `backend/v1/` - V1 backend details
- `backend/v2/` - V2 backend details  
- `backend/v3/` - V3 backend details
- `frontend/v1/` - V1 frontend details
- `frontend/v2/` - V2 frontend details
- `frontend/v3/` - V3 frontend details
