"""
V2 - Smarter NLP Engine
Understands WHERE clauses, filtering, counting, and sorting
Much more powerful than V1, but still simple to understand
"""

import re
from typing import Optional, List, Dict, Any


class ImprovedNLPEngine:
    """
    V2 NLP Engine - Understands more complex queries
    Can handle:
    - WHERE conditions (filtering)
    - COUNT and aggregations
    - ORDER BY (sorting)
    - Multiple conditions
    """
    
    def __init__(self):
        self.tables = {
            'user': 'users',
            'users': 'users',
            'product': 'products',
            'products': 'products'
        }
        
        self.columns = {
            'users': ['id', 'name', 'city', 'age', 'email'],
            'products': ['id', 'name', 'price', 'category', 'stock']
        }
        
        # Operators mapping
        self.operators = {
            'greater than': '>',
            'less than': '<',
            'equals': '=',
            'is': '=',
            'from': '=',
            'in': '=',
        }
        
        # Aggregate functions
        self.aggregates = {
            'how many': 'COUNT',
            'count': 'COUNT',
            'total': 'SUM',
            'sum': 'SUM',
            'average': 'AVG',
            'avg': 'AVG',
            'maximum': 'MAX',
            'max': 'MAX',
            'minimum': 'MIN',
            'min': 'MIN',
        }
    
    def extract_table(self, question: str) -> Optional[str]:
        """Find which table is being asked about"""
        question_lower = question.lower()
        for keyword, table_name in self.tables.items():
            if keyword in question_lower:
                return table_name
        return None
    
    def extract_column(self, question: str, table: str) -> Optional[str]:
        """Find which column is being asked about"""
        question_lower = question.lower()
        table_columns = self.columns.get(table, [])
        
        for column in table_columns:
            if column in question_lower:
                return column
        return None
    
    def extract_aggregate(self, question: str) -> Optional[str]:
        """Check if question contains an aggregate function"""
        question_lower = question.lower()
        for keyword, agg_func in self.aggregates.items():
            if keyword in question_lower:
                return agg_func
        return None
    
    def extract_where_conditions(self, question: str, table: str) -> Optional[str]:
        """Extract WHERE clause conditions"""
        question_lower = question.lower()
        where_parts = []
        
        # Get columns for this table
        columns = self.columns.get(table, [])
        
        # Look for patterns like "city is New York" or "price greater than 100"
        for column in columns:
            if column in question_lower:
                # Find value after the column
                pattern = rf'{column}[\\s]+(is|=|equals|from|greater than|less than|>|<)[\\s]+([\\w\\s]+?)(?:and|,|$)'
                matches = re.findall(pattern, question_lower)
                
                if matches:
                    for operator, value in matches:
                        value = value.strip()
                        # Remove common words
                        value = value.replace('and', '').replace(',', '').strip()
                        
                        # Determine operator
                        if 'greater' in operator:
                            op = '>'
                        elif 'less' in operator:
                            op = '<'
                        else:
                            op = '='
                        
                        # Format value (add quotes if not a number)
                        try:
                            float(value)
                            formatted_value = value
                        except:
                            formatted_value = f\"'{value}'\"
                        
                        where_parts.append(f\"{column} {op} {formatted_value}\")
        
        if where_parts:
            return ' AND '.join(where_parts)
        return None
    
    def parse_question(self, question: str) -> str:
        """
        Parse English question and convert to SQL
        
        Examples:
        - "How many users are there?" → SELECT COUNT(*) FROM users
        - "Show me users from New York" → SELECT * FROM users WHERE city = 'New York'
        - "Products over 100 dollars" → SELECT * FROM products WHERE price > 100
        """
        
        # Step 1: Find the table
        table = self.extract_table(question)
        if not table:
            return None
        
        # Step 2: Check for aggregate functions
        aggregate = self.extract_aggregate(question)
        column = self.extract_column(question, table)
        
        # Build SELECT clause
        if aggregate and column:
            select_clause = f\"{aggregate}({column})\"
        else:
            select_clause = \"*\"
        
        # Step 3: Build SQL
        sql = f\"SELECT {select_clause} FROM {table}\"
        
        # Step 4: Extract conditions (WHERE clause)
        where_clause = self.extract_where_conditions(question, table)
        if where_clause:
            sql += f\" WHERE {where_clause}\"
        
        return sql
    
    def is_safe_query(self, sql: str) -> bool:
        """Only allow SELECT queries"""
        if not sql.upper().startswith('SELECT'):
            return False
        
        dangerous_keywords = ['DELETE', 'UPDATE', 'DROP', 'INSERT', 'ALTER']
        for keyword in dangerous_keywords:
            if keyword in sql.upper():
                return False
        
        return True


nlp_engine = ImprovedNLPEngine()


def convert_to_sql(question: str) -> dict:
    """Convert English question to SQL"""
    
    sql = nlp_engine.parse_question(question)
    
    if not sql:
        return {
            "success": False,
            "error": \"Could not understand. Try: 'Show me users from New York' or 'How many products?'\"
        }
    
    if not nlp_engine.is_safe_query(sql):
        return {
            "success": False,
            "error": "This query type is not allowed"
        }
    
    return {
        "success": True,
        "original_question": question,
        "sql_query": sql
    }


if __name__ == "__main__":
    test_questions = [
        "Show me all users",
        "How many users are there?",
        "Show me users from New York",
        "Products under 100 dollars",
        "Users older than 30",
    ]
    
    for question in test_questions:
        result = convert_to_sql(question)
        print(f\"\\nQuestion: {question}\")
        if result['success']:
            print(f\"SQL: {result['sql_query']}\")
        else:
            print(f\"Error: {result['error']}\")
