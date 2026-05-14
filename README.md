# Database MCP Server

A production-style MCP server built with FastMCP. It exposes SQLite database operations as MCP tools so AI clients such as Claude Desktop or MCP Inspector can search, insert, and aggregate user records.

## Features

- FastMCP server named `Database MCP Server`
- SQLite database stored at `data/app.db`
- SQLAlchemy ORM model for the `users` table
- Pydantic validation for tool inputs
- MCP tools:
  - `search_users`
  - `insert_user`
  - `aggregate_users`
- MCP resources:
  - `schema://users`
  - `example://queries`
- Seed data for local testing
- Pytest tests with isolated temporary SQLite databases
- Makefile shortcuts for common commands

## Project Structure

```text
.
+-- app/
|   +-- main.py
|   +-- config.py
|   +-- tools/
|   +-- resources/
|   +-- database/
|   +-- models/
+-- tests/
+-- docs/
+-- screenshots/
+-- Makefile
+-- requirements.txt
+-- pytest.ini
```

## Requirements

- Python 3.11+
- Node.js and npm, only needed for MCP Inspector
- GNU Make, optional but recommended

On Windows, this project can be run from PowerShell.

## Setup

From the project directory:

```powershell
cd D:\mine\VinAI\day026_140526\2A202600214_ThuyTrang_Lab26
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
make install
```

If `make` is not available:

```powershell
python -m pip install -r requirements.txt
```

## Common Commands

```powershell
make help
```

Available commands:

```text
make install    Install Python dependencies
make test       Run pytest
make run        Run the MCP server
make seed       Seed the SQLite database
make inspector  Run MCP Inspector with this server
make clean      Remove caches and local SQLite data
```

## Run Tests

```powershell
make test
```

Expected result:

```text
6 passed
```

The tests use temporary SQLite databases, so they do not modify `data/app.db`.

## Run the MCP Server

```powershell
make run
```

This runs:

```powershell
python -m app.main
```

The terminal will stay open because the MCP server is waiting for a client connection. This is expected. The server is not a web app and does not open a browser page by itself.

Stop the server with `Ctrl+C`.

## Use MCP Inspector

The easiest way to test this project is MCP Inspector:

```powershell
make inspector
```

This runs:

```powershell
npx @modelcontextprotocol/inspector python -m app.main
```

In the Inspector UI:

1. Confirm the left panel shows `Connected`.
2. Open the `Tools` tab.
3. Click `List Tools`.
4. Select one of the available tools.
5. Enter JSON input and run the tool.

Example input for `search_users`:

```json
{
  "name": "Alice"
}
```

Example input for `insert_user`:

```json
{
  "name": "Trang",
  "age": 21,
  "email": "trang@example.com"
}
```

Example input for `aggregate_users`:

```json
{}
```

If `insert_user` returns `Email already exists.`, use a different email address.

## MCP Resources

In MCP Inspector:

1. Open the `Resources` tab.
2. Click `List Resources`.
3. Select one of:
   - `schema://users`
   - `example://queries`

`schema://users` returns the database schema.

`example://queries` returns example MCP tool calls.

## Claude Desktop Configuration

Add this server to your Claude Desktop configuration file:

```json
{
  "mcpServers": {
    "db-server": {
      "command": "python",
      "args": ["-m", "app.main"],
      "env": {
        "PYTHONPATH": "D:\\mine\\VinAI\\day026_140526\\2A202600214_ThuyTrang_Lab26"
      }
    }
  }
}
```

Restart Claude Desktop after editing the config.

Example prompts:

- "Search users older than 25."
- "Insert a user named Frank, age 42, email frank@example.com."
- "What is the average age of users in the database?"
- "Show me the users table schema."

## Database

The default database file is:

```text
data/app.db
```

The `users` table has this structure:

```text
id     integer primary key
name   string not null
age    integer not null
email  string not null unique
```

Sample users are inserted automatically when the server starts if the database is empty.

## Screenshots

Place MCP Inspector and Claude Desktop screenshots in the `screenshots/` directory.
