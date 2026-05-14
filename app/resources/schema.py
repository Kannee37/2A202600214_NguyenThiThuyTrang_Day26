def get_users_schema() -> str:
    """Return database schema for the users table."""
    return """
CREATE TABLE users (
    id INTEGER NOT NULL PRIMARY KEY,
    name VARCHAR NOT NULL,
    age INTEGER NOT NULL,
    email VARCHAR NOT NULL UNIQUE
);
CREATE INDEX ix_users_name ON users (name);
CREATE INDEX ix_users_email ON users (email);
"""

def get_example_queries() -> str:
    """Return example MCP tool calls."""
    return """
Example tool calls:

1. Insert a user:
insert_user(name="Alice", age=22, email="alice@gmail.com")

2. Search users:
search_users(name="Alice")
search_users(min_age=20, max_age=30)

3. Aggregate users:
aggregate_users()
"""
