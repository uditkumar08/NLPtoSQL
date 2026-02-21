"""
V3 - Advanced Database with Relationships
Now we have ORDER, SALES, and other tables to support complex queries
"""

import sqlite3
import os

DATABASE_PATH = "sample_data_v3.db"


def init_database():
    """Initialize V3 database with relationships"""
    
    if os.path.exists(DATABASE_PATH):
        os.remove(DATABASE_PATH)
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # USERS table
    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            name TEXT,
            city TEXT,
            age INTEGER,
            email TEXT
        )
    ''')
    
    users_data = [
        (1, 'John Smith', 'New York', 28, 'john@example.com'),
        (2, 'Alice Johnson', 'Los Angeles', 34, 'alice@example.com'),
        (3, 'Mike Davis', 'New York', 25, 'mike@example.com'),
        (4, 'Sarah Wilson', 'Chicago', 29, 'sarah@example.com'),
        (5, 'Tom Brown', 'New York', 35, 'tom@example.com'),
        (6, 'Emily White', 'Los Angeles', 31, 'emily@example.com'),
        (7, 'Chris Green', 'Chicago', 27, 'chris@example.com'),
    ]
    cursor.executemany('INSERT INTO users VALUES (?, ?, ?, ?, ?)', users_data)
    
    # PRODUCTS table
    cursor.execute('''
        CREATE TABLE products (
            id INTEGER PRIMARY KEY,
            name TEXT,
            price REAL,
            category TEXT,
            stock INTEGER
        )
    ''')
    
    products_data = [
        (1, 'Laptop', 799.99, 'Electronics', 10),
        (2, 'Phone', 499.99, 'Electronics', 25),
        (3, 'Desk', 199.99, 'Furniture', 5),
        (4, 'Chair', 149.99, 'Furniture', 15),
        (5, 'Monitor', 299.99, 'Electronics', 8),
        (6, 'Keyboard', 79.99, 'Accessories', 30),
        (7, 'Mouse', 29.99, 'Accessories', 50),
    ]
    cursor.executemany('INSERT INTO products VALUES (?, ?, ?, ?, ?)', products_data)
    
    # ORDERS table (connects users and products)
    cursor.execute('''
        CREATE TABLE orders (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            product_id INTEGER,
            quantity INTEGER,
            total_price REAL,
            order_date DATE,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    ''')
    
    orders_data = [
        (1, 1, 1, 1, 799.99, '2024-01-15'),
        (2, 2, 2, 2, 999.98, '2024-01-20'),
        (3, 1, 5, 1, 299.99, '2024-02-01'),
        (4, 3, 2, 1, 499.99, '2024-02-05'),
        (5, 4, 3, 2, 399.98, '2024-02-10'),
        (6, 2, 6, 3, 239.97, '2024-02-15'),
        (7, 5, 1, 1, 799.99, '2024-02-20'),
        (8, 6, 7, 5, 149.95, '2024-02-25'),
    ]
    cursor.executemany('INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?)', orders_data)
    
    conn.commit()
    conn.close()
    print(f\"✅ Database V3 initialized at {DATABASE_PATH}\")


def get_connection():
    """Get connection to database"""
    return sqlite3.connect(DATABASE_PATH)


def execute_query(query: str):
    \"\"\"Execute query and return results\"\"\"
    try:
        conn = get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute(query)
        
        results = cursor.fetchall()
        columns = [description[0] for description in cursor.description] if cursor.description else []
        
        conn.close()
        
        data = [dict(row) for row in results]
        
        return {
            \"success\": True,
            \"data\": data,
            \"columns\": columns,
            \"count\": len(data)
        }
    except Exception as e:
        return {
            \"success\": False,
            \"error\": str(e)
        }


if __name__ == \"__main__\":
    init_database()
