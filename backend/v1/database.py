"""
V1 - Simple Database Setup
This creates a sample SQLite database with basic tables
"""

import sqlite3
import os

DATABASE_PATH = "sample_data.db"


def init_database():
    """Initialize the database with sample tables and data"""
    
    # Delete old database if exists
    if os.path.exists(DATABASE_PATH):
        os.remove(DATABASE_PATH)
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Create USERS table
    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            name TEXT,
            city TEXT,
            age INTEGER,
            email TEXT
        )
    ''')
    
    # Insert sample data
    users_data = [
        (1, 'John Smith', 'New York', 28, 'john@example.com'),
        (2, 'Alice Johnson', 'Los Angeles', 34, 'alice@example.com'),
        (3, 'Mike Davis', 'New York', 25, 'mike@example.com'),
        (4, 'Sarah Wilson', 'Chicago', 29, 'sarah@example.com'),
        (5, 'Tom Brown', 'New York', 35, 'tom@example.com'),
    ]
    cursor.executemany('INSERT INTO users VALUES (?, ?, ?, ?, ?)', users_data)
    
    # Create PRODUCTS table
    cursor.execute('''
        CREATE TABLE products (
            id INTEGER PRIMARY KEY,
            name TEXT,
            price REAL,
            category TEXT
        )
    ''')
    
    products_data = [
        (1, 'Laptop', 799.99, 'Electronics'),
        (2, 'Phone', 499.99, 'Electronics'),
        (3, 'Desk', 199.99, 'Furniture'),
        (4, 'Chair', 149.99, 'Furniture'),
        (5, 'Monitor', 299.99, 'Electronics'),
    ]
    cursor.executemany('INSERT INTO products VALUES (?, ?, ?, ?)', products_data)
    
    conn.commit()
    conn.close()
    print(f"✅ Database initialized at {DATABASE_PATH}")


def get_connection():
    """Get a connection to the database"""
    return sqlite3.connect(DATABASE_PATH)


def execute_query(query: str):
    """Execute a query and return results"""
    try:
        conn = get_connection()
        conn.row_factory = sqlite3.Row  # Returns rows as dictionaries
        cursor = conn.cursor()
        cursor.execute(query)
        
        # Get results
        results = cursor.fetchall()
        columns = [description[0] for description in cursor.description] if cursor.description else []
        
        conn.close()
        
        # Convert to list of dictionaries
        data = [dict(row) for row in results]
        
        return {
            "success": True,
            "data": data,
            "columns": columns,
            "count": len(data)
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }


if __name__ == "__main__":
    init_database()
