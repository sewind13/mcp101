# mcp101

A minimal local MCP server in Python (`my_server.py`: one tool `calculate_area`, one resource `memo://notes`, built with `FastMCP` from the `mcp` SDK), plus notes on wiring it and `dbt-mcp` into Continue (with Ollama models) and VS Code Copilot.

Status: learning sandbox — last commit 2026-03-22

Docs: https://docs.continue.dev/guides/ollama-guide

## 1. Add decpendemcy
- Run command `uv add fastmcp`
- In a fresh clone, `uv sync` installs what `pyproject.toml` already lists (`fastmcp`, `mcp[cli]`)

## 2. Create interface of MCP server
- Check file `my_server.py`

## 3. Debug MCP server
- run `uv run mcp dev my_server.py`

## 4. Config a MCP to use with the local LLM (Ollama)
- Press `Ctrl + Shift + P` to open command pallete.
- Type `"MCP: Open User Configuration"` to open MCP configuration.
- Add local MPC in the configuration
```
{
  "mcpServers": {
    "my-python-server": {
      "command": "python",
      "args": ["/Users/pluto/Documents/git/mcp101/my_server.py"], 
      "env": {}
    }
  }
}
```
- Add local MCP on the Continue configuration
```
name: My Config
version: 1.0.0
schema: v1
models:
  - name: llama3.1:latest (Tool Mode)
    provider: openai      # <--- เปลี่ยนจาก ollama เป็น openai
    model: llama3.1:latest
    apiBase: http://localhost:11434/v1  # <--- เติม /v1 ต่อท้ายพอร์ตเดิม
    apiKey: "ollama"
    systemMessage: "You are a helpful assistant. You have access to tools. You MUST invoke tools using the proper tool calling API. DO NOT output raw JSON blocks in the chat."
    roles:
      - chat
      - edit
      - apply
    defaultCompletionOptions:
      temperature: 0.7
      maxTokens: 1500
  
mcpServers:
  - name: "my_local_tools"
    command: "/Users/pluto/Documents/git/mcp101/.venv/bin/mcp"
    args: 
      - "run"
      - "/Users/pluto/Documents/git/mcp101/my_server.py"
```

## 5. Config a MCP to use with the copilot in the vscode
- Create folder `.vscode` under exsting proeject
- Create file `mcp.json` under the `.vscode` folder in the previous step
- Write the configuration in the `mcp.json`
```
{
  "servers": {
    "my_local_tools": {
      "command": "/Users/pluto/Documents/git/mcp101/.venv/bin/python",
      "args": [
        "/Users/pluto/Documents/git/mcp101/my_server.py"
      ]
    },
    "dbt_local": {
      "command": "uvx",
      "args": [
        "dbt-mcp"
      ],
      "env": {
        "DBT_PROJECT_DIR": "/Users/pluto/Documents/git/ชื่อโฟลเดอร์_dbt_ของคุณ",
        "DBT_PATH": "/Users/pluto/path/to/bin/dbt"
      }
    }
  }
}
```
- Clicks `Ctrl + Shift + P` and search for `Developer: Reload Window` to reload the window
- Clicks `Ctrl + Shift + P` and search for `MCP: List Server` and select `{local_mcp}`
- Start the mcp ({local_mcp})
- Run `Inspector MPC`
  - Declare environment variable
  """
  export DBT_PROJECT_DIR="/Users/pluto/Documents/git/ชื่อโฟลเดอร์_dbt_ของคุณ"
  export DBT_PATH="/Users/pluto/path/to/bin/dbt"
  """
  - Run command to open MCP inspector `npx @modelcontextprotocol/inspector uvx dbt-mcp`
  - Open the url `http://localhost:5173`


## Example backup of the Continue configuration
```
name: My Config
version: 1.0.0
schema: v1
models:
  - name: qwen2.5-coder:1.5b
    provider: ollama
    model: qwen2.5-coder:1.5b
    apiBase: http://localhost:11434
    roles:
      - autocomplete
    defaultCompletionOptions:
      temperature: 0.7
      maxTokens: 1500
  - name: qwen2.5-coder:14b
    provider: ollama
    model: qwen2.5-coder:14b
    apiBase: http://localhost:11434
    roles:
      - chat
      - edit
      - apply
    defaultCompletionOptions:
      temperature: 0.7
      maxTokens: 1500

  - name: llama3.1:latest (Tool Mode)
    provider: openai      # <--- เปลี่ยนจาก ollama เป็น openai
    model: llama3.1:latest
    apiBase: http://localhost:11434/v1  # <--- เติม /v1 ต่อท้ายพอร์ตเดิม
    apiKey: "ollama"
    systemMessage: "You are a helpful assistant. You have access to tools. You MUST invoke tools using the proper tool calling API. DO NOT output raw JSON blocks in the chat."
    roles:
      - chat
      - edit
      - apply
    defaultCompletionOptions:
      temperature: 0.7
      maxTokens: 1500
  
mcpServers:
  - name: "my_local_tools"
    command: "/Users/pluto/Documents/git/mcp101/.venv/bin/mcp"
    args: 
      - "run"
      - "/Users/pluto/Documents/git/mcp101/my_server.py"

  - name: "dbt_local"
    command: "uvx" # ใช้ uvx เพื่อรันแพ็กเกจ dbt-mcp ได้โดยตรงแบบไม่ต้องโหลดมาติดตั้งเอง
    args: 
      - "dbt-mcp"
    env:
      # ใส่ Path โฟลเดอร์โปรเจกต์ dbt ของคุณ
      DBT_PROJECT_DIR: "/Users/pluto/Documents/git/ชื่อโฟลเดอร์โปรเจกต์_dbt_ของคุณ" 
      # ใส่ Path ของตัวรัน dbt ที่ได้จากคำสั่ง which dbt
      DBT_PATH: "/Users/pluto/path/to/bin/dbt"
  ```

## Related repos
- dbt101 — a dbt project of the kind `dbt-mcp` points at via `DBT_PROJECT_DIR`
