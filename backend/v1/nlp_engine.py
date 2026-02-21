"""
V1 - Simple NLP Engine
Converts basic English questions to SQL queries
This is the brain of the system - takes English and makes SQL
"""

import re


class SimpleNLPEngine:
    """
    A very simple NLP engine for beginners.
    It uses keyword matching to convert English to SQL.
    """
    
    def __init__(self):
        # Define table names
        self.tables = {
            'user': 'users',
            'users': 'users',
            'product': 'products',
            'products': 'products'
        }
        
        # Define column names for each table
        self.columns = {
            'users': ['id', 'name', 'city', 'age', 'email'],
            'products': ['id', 'name', 'price', 'category']
        }
    
    def parse_question(self, question: str) -> str:
        """
        Parse a simple English question and convert to SQL.
        
        Examples:
        - "Show me all users" → SELECT * FROM users
        - "Get all products" → SELECT * FROM products
        - "List users" → SELECT * FROM users
        """
        
        question = question.lower().strip()
        
        # Find which table we're asking about
        table = None
        for keyword, table_name in self.tables.items():
            if keyword in question:
                table = table_name
                break
        
        # If no table found, return error
        if not table:
            return None
        
        # Default: SELECT ALL
        # In V1, we just return all data from the table
        sql = f"SELECT * FROM {table}"
        
        return sql
    
    def is_safe_query(self, sql: str) -> bool:
        """
        Check if the query is safe (V1 - only allows SELECT)
        This prevents accidental data deletion
        """
        # Only allow SELECT queries
        if not sql.upper().startswith('SELECT'):
            return False
        
        # Don't allow DELETE, UPDATE, DROP, INSERT
        dangerous_keywords = ['DELETE', 'UPDATE', 'DROP', 'INSERT']
        for keyword in dangerous_keywords:
            if keyword in sql.upper():
                return False
        
        return True


# Create a global instance
nlp_engine = SimpleNLPEngine()


def convert_to_sql(question: str) -> dict:
    """
    Main function to convert English to SQL.
    Returns a dictionary with the SQL query and metadata.
    """
    
    sql = nlp_engine.parse_question(question)
    
    if not sql:
        return {
            "success": False,
            "error": "Could not understand your question. Try: 'Show me all users' or 'Get all products'"
        }
    
    if not nlp_engine.is_safe_query(sql):
        return {
            "success": False,
            "error": "This query type is not allowed for safety reasons"
        }
    
    return {
        "success": True,
        "original_question": question,
        "sql_query": sql
    }


if __name__ == "__main__":
    # Test the engine
    test_questions = [
        "Show me all users",
        "Get all products",
        "List users",
    ]
    
    for question in test_questions:
        result = convert_to_sql(question)
        print(f"\nQuestion: {question}")
        if result['success']:
            print(f"SQL: {result['sql_query']}")
        else:
            print(f"Error: {result['error']}")
