# Architecture

The Database MCP Server is built using a clean, modular architecture based on FastMCP.

## Components

- **FastMCP**: Provides the core MCP server functionality, routing, and tool/resource registration.
- **SQLAlchemy ORM**: Handles database connections, schema definitions, and queries using SQLite.
- **Pydantic**: Validates input data for all tool requests.
- **SQLite**: The underlying database storage.

## Directory Structure

- `app/tools/`: Contains the business logic for each MCP tool.
- `app/resources/`: Contains the logic for providing MCP resources.
- `app/database/`: Database connection, models, and seeding logic.
- `app/models/`: Pydantic request models for input validation.

## Data Flow

1. Client (Claude/Inspector) sends a request to the MCP server.
2. FastMCP receives the request and routes it to the corresponding tool or resource.
3. For tools, Pydantic validates the input parameters.
4. The tool interacts with the database via SQLAlchemy.
5. Results are formatted as JSON-serializable dictionaries and returned to FastMCP.
6. FastMCP sends the response back to the client.
