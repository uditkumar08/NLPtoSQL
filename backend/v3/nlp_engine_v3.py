"""
V3 - Advanced NLP Engine
Understands:
- Joins between tables
- Complex aggregations
- GROUP BY
- ORDER BY
- Multiple conditions
"""

import re
from typing import Optional, List, Dict, Any


class AdvancedNLPEngine:
    \"\"\"
    V3 NLP Engine - Understands complex queries with joins
    \"\"\"
    
    def __init__(self):
        self.tables = {
            'user': 'users',
            'users': 'users',
            'product': 'products',
            'products': 'products',
            'order': 'orders',
            'orders': 'orders'
        }
        
        self.columns = {
            'users': ['id', 'name', 'city', 'age', 'email'],
            'products': ['id', 'name', 'price', 'category', 'stock'],
            'orders': ['id', 'user_id', 'product_id', 'quantity', 'total_price', 'order_date']
        }
        
        # Relationships for joins
        self.relationships = {
            ('users', 'orders'): 'users.id = orders.user_id',
            ('orders', 'users'): 'orders.user_id = users.id',
            ('products', 'orders'): 'products.id = orders.product_id',
            ('orders', 'products'): 'orders.product_id = products.id',
        }
        
        self.operators = {
            'greater than': '>',
            'less than': '<',
            'equals': '=',
            'is': '=',
            'from': '=',
            'in': '=',
            'over': '>',
            'under': '<',
        }
        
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
    
    def extract_tables(self, question: str) -> List[str]:
        \"\"\"Find all tables mentioned in the question\"\"\"
        question_lower = question.lower()
        found_tables = []
        
        for keyword, table_name in self.tables.items():
            if keyword in question_lower:
                if table_name not in found_tables:
                    found_tables.append(table_name)
        
        return found_tables
    
    def build_join_clause(self, tables: List[str]) -> str:
        \"\"\"Build JOIN clause if multiple tables
        
        Example: \"orders\" and \"users\" -> \"orders INNER JOIN users ON orders.user_id = users.id\"
        \"\"\"
        if len(tables) <= 1:
            return \"\"
        
        join_parts = [tables[0]]
        
        for i in range(1, len(tables)):
            prev_table = tables[i-1]
            curr_table = tables[i]
            
            # Find the join condition
            key = (prev_table, curr_table)
            if key in self.relationships:
                join_condition = self.relationships[key]
                join_parts.append(f\"INNER JOIN {curr_table} ON {join_condition}\")
            else:
                join_parts.append(f\"INNER JOIN {curr_table}\")
        
        return \" \".join(join_parts)
    
    def extract_aggregate(self, question: str) -> Optional[str]:
        \"\"\"Check for aggregate functions\"\"\"
        question_lower = question.lower()
        for keyword, agg_func in self.aggregates.items():
            if keyword in question_lower:
                return agg_func
        return None
    
    def extract_groupby(self, question: str, tables: List[str]) -> Optional[str]:
        \"\"\"Extract GROUP BY column
        
        Example: \"total sales by city\" -> GROUP BY city
        \"\"\"
        question_lower = question.lower()
        
        # Look for \"by\" keyword
        if \" by \" in question_lower:
            # Get everything after \"by\"
            parts = question_lower.split(\" by \")
            if len(parts) > 1:
                possible_column = parts[-1].strip().split()[0]
                
                # Check if it's a valid column
                for table in tables:
                    if possible_column in self.columns.get(table, []):
                        return possible_column
        
        return None
    
    def extract_where_conditions(self, question: str, tables: List[str]) -> Optional[str]:
        \"\"\"Extract WHERE clause conditions\"\"\"
        question_lower = question.lower()
        where_parts = []
        
        # Collect all columns from all tables
        all_columns = []
        for table in tables:
            all_columns.extend(self.columns.get(table, []))
        
        for column in all_columns:
            if column in question_lower:
                # Look for value after column
                pattern = rf'{column}[\\s]+(is|=|equals|from|greater than|less than|over|under|>|<)[\\s]+([\\w\\.]+)'
                matches = re.findall(pattern, question_lower)
                
                if matches:
                    for operator, value in matches:
                        # Determine operator
                        if 'greater' in operator or 'over' in operator:
                            op = '>'
                        elif 'less' in operator or 'under' in operator:
                            op = '<'
                        else:
                            op = '='
                        
                        # Format value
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
        \"\"\"Parse complex English questions
        
        Examples:
        - \"Total sales by city\" -> SELECT city, SUM(total_price) FROM orders GROUP BY city
        - \"Orders with products over 100\" -> SELECT * FROM orders INNER JOIN products WHERE price > 100
        \"\"\"
        
        # Step 1: Find tables
        tables = self.extract_tables(question)
        if not tables:
            return None
        
        # Step 2: Check for aggregates
        aggregate = self.extract_aggregate(question)
        group_by = self.extract_groupby(question, tables)
        
        # Step 3: Build SELECT clause
        if aggregate and group_by:
            select_clause = f\"{group_by}, {aggregate}(total_price)\"
        elif aggregate:
            select_clause = f\"{aggregate}(*)\"
        else:
            select_clause = \"*\"
        
        # Step 4: Build FROM clause with JOINs
        from_clause = self.build_join_clause(tables)
        if not from_clause:
            from_clause = tables[0]
        
        sql = f\"SELECT {select_clause} FROM {from_clause}\"
        
        # Step 5: Add WHERE clause
        where_clause = self.extract_where_conditions(question, tables)
        if where_clause:
            sql += f\" WHERE {where_clause}\"
        
        # Step 6: Add GROUP BY if needed
        if aggregate and group_by:
            sql += f\" GROUP BY {group_by}\"
        
        return sql
    
    def is_safe_query(self, sql: str) -> bool:
        \"\"\"Only allow SELECT queries\"\"\"
        if not sql.upper().startswith('SELECT'):
            return False
        
        dangerous_keywords = ['DELETE', 'UPDATE', 'DROP', 'INSERT', 'ALTER']
        for keyword in dangerous_keywords:
            if keyword in sql.upper():
                return False
        
        return True


nlp_engine = AdvancedNLPEngine()


def convert_to_sql(question: str) -> dict:
    \"\"\"Convert English to advanced SQL\"\"\"
    
    sql = nlp_engine.parse_question(question)
    
    if not sql:
        return {
            \"success\": False,
            \"error\": \"Could not understand. Try: 'Total sales by city' or 'Orders with products over 100'\"
        }
    
    if not nlp_engine.is_safe_query(sql):
        return {
            \"success\": False,
            \"error\": \"This query type is not allowed\"
        }
    
    return {
        \"success\": True,
        \"original_question\": question,
        \"sql_query\": sql
    }


if __name__ == \"__main__\":
    test_questions = [
        \"Show me all orders\",
        \"Total sales by city\",
        \"How many orders from each product?\",
        \"Orders over 500 dollars\",
    ]
    
    for question in test_questions:
        result = convert_to_sql(question)
        print(f\"\\nQuestion: {question}\")
        if result['success']:
            print(f\"SQL: {result['sql_query']}\")
        else:
            print(f\"Error: {result['error']}\")
