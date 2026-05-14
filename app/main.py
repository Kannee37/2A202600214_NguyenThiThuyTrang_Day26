import logging
from typing import Optional
from fastmcp import FastMCP
from app.tools.search import search_users as search_users_impl
from app.tools.insert import insert_user as insert_user_impl
from app.tools.aggregate import aggregate_users as aggregate_users_impl
from app.resources.schema import get_users_schema, get_example_queries
from app.database.seed import seed_database

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Seed database on startup
seed_database()

# Create FastMCP server
mcp = FastMCP("Database MCP Server")

# Register Tools
@mcp.tool(name="search_users")
def search_users(
    name: Optional[str] = None,
    min_age: Optional[int] = None,
    max_age: Optional[int] = None,
):
    """
    Search users by name, minimum age, or maximum age.
    """
    return search_users_impl(name, min_age, max_age)

@mcp.tool(name="insert_user")
def insert_user(name: str, age: int, email: str):
    """
    Insert new user into database.
    """
    return insert_user_impl(name, age, email)

@mcp.tool(name="aggregate_users")
def aggregate_users():
    """
    Aggregate statistics from database including total users, average age, min age, and max age.
    """
    return aggregate_users_impl()

# Register Resources
@mcp.resource("schema://users")
def read_schema() -> str:
    """Return database schema."""
    return get_users_schema()

@mcp.resource("example://queries")
def read_examples() -> str:
    """Return example MCP tool calls."""
    return get_example_queries()

if __name__ == "__main__":
    logger.info("Starting Database MCP Server...")
    mcp.run()
