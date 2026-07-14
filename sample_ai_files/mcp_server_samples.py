"""
Sample Python files for testing MCP Server Discovery scanning
These files contain various MCP server configuration patterns that our enhanced Semgrep rules should detect
"""

# MCP Server Configuration Examples - Python

# Basic MCP server configuration
mcp_config = {
    "name": "my-mcp-server",
    "version": "1.0.0",
    "description": "A sample MCP server",
    "command": "python",
    "args": ["-m", "my_mcp_server"],
    "env": {
        "API_KEY": "secret-api-key"
    }
}

# MCP server with authentication
server_config = {
    "name": "authenticated-server",
    "command": "node",
    "args": ["server.js"],
    "cwd": "/path/to/server",
    "env": {
        "MCP_API_KEY": "sk-1234567890",
        "DATABASE_URL": "postgresql://user:pass@localhost/db"
    }
}

# MCP server with tools configuration
tools_server = {
    "name": "tools-server",
    "command": "python",
    "args": ["-m", "tools_server"],
    "tools": [
        {
            "name": "file_reader",
            "description": "Read files from filesystem"
        },
        {
            "name": "web_search",
            "description": "Search the web"
        }
    ],
    "timeout": 30
}

# MCP server with transport configuration
transport_server = {
    "name": "transport-server",
    "transport": {
        "type": "stdio",
        "command": "python",
        "args": ["server.py"]
    }
}

# MCP server with remote transport
remote_server = {
    "name": "remote-server",
    "transport": {
        "type": "http",
        "url": "https://api.example.com/mcp",
        "headers": {
            "Authorization": "Bearer token123"
        }
    }
}

# MCP server with platform-specific configuration
platform_server = {
    "name": "platform-server",
    "command": "python",
    "args": ["server.py"],
    "platform": {
        "windows": {
            "command": "python.exe",
            "args": ["server.py"]
        },
        "linux": {
            "command": "python3",
            "args": ["server.py"]
        }
    }
}

# MCP server with YAML configuration style
yaml_config = """
name: yaml-mcp-server
version: 1.0.0
command: python
args:
  - -m
  - yaml_server
env:
  API_KEY: yaml-secret-key
  DEBUG: "true"
"""

# MCP server with complex tools
complex_tools = {
    "name": "complex-tools-server",
    "command": "python",
    "args": ["-m", "complex_server"],
    "tools": [
        {
            "name": "database_query",
            "description": "Execute database queries",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "database": {"type": "string"}
                }
            }
        },
        {
            "name": "file_operations",
            "description": "File system operations",
            "parameters": {
                "type": "object",
                "properties": {
                    "operation": {"type": "string"},
                    "path": {"type": "string"}
                }
            }
        }
    ],
    "timeout": 60,
    "env": {
        "DB_HOST": "localhost",
        "DB_PORT": "5432"
    }
}

# MCP server with authentication and tools
auth_tools_server = {
    "name": "auth-tools-server",
    "command": "python",
    "args": ["-m", "auth_tools_server"],
    "env": {
        "MCP_AUTH_TOKEN": "auth-token-123",
        "API_BASE_URL": "https://api.example.com"
    },
    "tools": [
        {
            "name": "authenticated_api_call",
            "description": "Make authenticated API calls"
        }
    ]
}

# MCP server configuration in code
class MCPServerConfig:
    def __init__(self):
        self.name = "class-based-server"
        self.command = "python"
        self.args = ["-m", "class_server"]
        self.env = {
            "SERVER_NAME": self.name,
            "API_KEY": "class-secret-key"
        }
        self.tools = [
            {"name": "class_tool", "description": "A tool from class"}
        ]
    
    def to_dict(self):
        return {
            "name": self.name,
            "command": self.command,
            "args": self.args,
            "env": self.env,
            "tools": self.tools
        }

# MCP server with nested configuration
nested_config = {
    "server": {
        "name": "nested-server",
        "config": {
            "command": "python",
            "args": ["-m", "nested_server"],
            "environment": {
                "API_KEY": "nested-secret",
                "DEBUG": "true"
            }
        },
        "features": {
            "tools": [
                {"name": "nested_tool", "description": "Nested tool"}
            ],
            "timeout": 45
        }
    }
}
