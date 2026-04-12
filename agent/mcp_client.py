import asyncio
import os
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def async_call_mcp_tool(server_script_path: str, tool_name: str, arguments: dict) -> str:
    # Use python executable from the virtual environment if available, else system python
    python_exe = "python"
    venv_python = os.path.join(os.path.dirname(os.path.abspath(__file__)), "venv", "Scripts", "python.exe")
    if os.path.exists(venv_python):
        python_exe = venv_python
        
    server_params = StdioServerParameters(
        command=python_exe,
        args=[server_script_path]
    )
    
    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                # Initialize connection to the remote MCP server
                await session.initialize()
                
                # Fetch available tools just for debugging/logging (optional)
                # tools = await session.list_tools()
                
                # Execute the actual JSON-RPC tool call payload
                result = await session.call_tool(tool_name, arguments)
                
                if result.isError:
                    return f"MCP Tool Error: {''.join(c.text for c in result.content if getattr(c, 'type', '') == 'text')}"
                
                return "\n".join(c.text for c in result.content if getattr(c, 'type', '') == 'text')
    except Exception as e:
        return f"Failed to connect to MCP Server: {str(e)}"

def call_mcp_tool(server_script_path: str, tool_name: str, arguments: dict):
    """
    Synchronous wrapper to allow normal agent functions 
    to execute MCP Client sub-processes seamlessly.
    """
    return asyncio.run(async_call_mcp_tool(server_script_path, tool_name, arguments))
