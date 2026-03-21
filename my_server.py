from mcp.server.fastmcp import FastMCP

# Create an interface of MCP server
mcp = FastMCP("MyFirstServer")

# 2. Create tool that provides functionality to the server
@mcp.tool()
def calculate_area(width: int, height: int) -> str:
    """Calculating area of rectangle"""
    area = width * height
    return f"Area is {area} square units"

# 3. Create resource that provides data to the server
@mcp.resource("memo://notes")
def get_notes() -> str:
    """Fetching notes from the server"""
    return "บันทึก: วันนี้ต้องเรียนเรื่อง MCP และเขียน Python บน VS Code"

if __name__ == "__main__":
    mcp.run()
