# Claude Desktop Setup

To integrate this MCP server with Claude Desktop, you need to add it to your Claude Desktop configuration file.

## Configuration

Add the following to your Claude Desktop config file:

```json
{
  "mcpServers": {
    "db-server": {
      "command": "python",
      "args": ["/absolute/path/to/mcp-db-server/app/main.py"]
    }
  }
}
```

*Note: Replace `/absolute/path/to/mcp-db-server` with the actual path to your repository.*

## Usage

Once configured, restart Claude Desktop. You can now prompt Claude with requests like:

- "What users are in the database?"
- "Can you add a user named Dave who is 29 with email dave@test.com?"
- "Show me the database schema."
