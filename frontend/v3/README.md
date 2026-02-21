# Frontend V3 - Advanced Features

Professional-grade frontend with advanced query capabilities.

## New in V3

- JOINS between multiple tables (users, products, orders)
- Complex GROUP BY aggregations
- Advanced WHERE filtering
- Better visualization
- Professional dark SQL editor

## Setup

```bash
cd frontend/v3
# Open public/index.html in your browser
```

## Advanced Example Questions

- "Total sales by city"
- "How many orders from each product?"
- "Orders over 500 dollars"
- "Product sales by category"
- "Show me all orders with customer names"

## Database Schema (V3)

```
USERS (id, name, city, age, email)
   ↓
ORDERS (id, user_id, product_id, quantity, total_price, order_date)
   ↓
PRODUCTS (id, name, price, category, stock)
```

## Capabilities

- ✅ Multi-table JOINs
- ✅ GROUP BY aggregations
- ✅ COUNT, SUM, AVG, MAX, MIN
- ✅ WHERE clauses with multiple conditions
- ✅ Professional SQL display

## What's Different from V2

V2 handles simple queries like:
- "Users from New York"
- "How many users?"

V3 handles complex queries like:
- "Total revenue by city for the top 5 products"
- "Show me customers and their orders grouped by city"
- Multi-table relationships with aggregations
