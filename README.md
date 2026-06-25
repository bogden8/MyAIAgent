# MyAIAgent
!this was made only for learning purposes - this is just a project and a toy-agent!
A command-line AI coding agent built with Python and the Google Gemini API. Given a prompt describing a bug, the agent autonomously explores the codebase, reads and modifies files, runs tests, and verifies fixes — without any further input from the user.

Built as part of the [boot.dev](https://www.boot.dev) AI Agents course.

## How It Works

The agent runs a **tool-calling loop** powered by Gemini 2.5 Flash. On each iteration it either calls one of its four tools or, once it has an answer, returns a final text response. The loop caps at 20 iterations to prevent runaway execution.

```
User prompt (CLI)
    │
    ▼
Gemini 2.5 Flash  ──── system prompt ────▶ decides: call a tool or respond?
    │                                              │
    │  tool call                                   │ final response
    ▼                                              ▼
call_function()                             print & exit
    ├── get_files_info    → list directory contents
    ├── get_file_content  → read a file
    ├── write_file        → overwrite a file with new content
    └── run_python_file   → execute a Python file and capture output
    │
    ▼
result fed back into message history → repeat
```

## Project Structure

```
MyAIAgent/
├── main.py                    # Agentic loop — CLI entry point, Gemini calls, tool dispatch
├── prompts.py                 # System prompt defining the agent's behaviour and rules
├── functions/
│   ├── get_files_info.py      # Tool: list files and metadata in a directory
│   ├── get_file_content.py    # Tool: read file contents (with sandbox path enforcement)
│   ├── write_file.py          # Tool: write or overwrite a file
│   ├── run_python_file.py     # Tool: run a Python script and return stdout/stderr
│   ├── call_function.py       # Dispatcher: maps Gemini tool calls to Python functions
│   └── schema.py              # Gemini tool schema definitions
├── calculator/                # Target buggy codebase used to demo the agent
├── test_get_files_info.py     # Manual tests for the get_files_info tool
├── test_get_file_content.py   # Manual tests for the get_file_content tool
├── test_run_python_file.py    # Manual tests for the run_python_file tool
├── test_write_file.py         # Manual tests for the write_file tool
└── pyproject.toml             # Dependencies managed with uv
```

## Usage

```bash
# Clone and install
git clone https://github.com/bogden8/MyAIAgent.git
cd MyAIAgent
uv sync

# Add your Gemini API key
echo "GEMINI_API_KEY=your_key_here" > .env

# Run the agent with a prompt
uv run main.py "there is a bug in the calculator, 3 + 7 * 2 should be 17 not 20"

# Run with verbose tool output
uv run main.py "there is a bug in the calculator, 3 + 7 * 2 should be 17 not 20" --verbose
```

The `--verbose` flag prints each tool call result as the agent works through the problem.

## What the Agent Can Do

| Tool | Description |
|------|-------------|
| `get_files_info` | List files and directories, with size and type info |
| `get_file_content` | Read the contents of any file in the working directory |
| `write_file` | Write new content to a file (used to apply fixes) |
| `run_python_file` | Execute a Python file and capture its output |

All file operations are sandboxed to the working directory — the agent cannot read or write paths outside the project root.

## Skills Demonstrated

- Building an agentic tool-calling loop with the Google Gemini API
- Designing and registering custom tools via the Gemini function-calling schema
- Sandboxed file system access and Python subprocess execution
- System prompt engineering for autonomous, zero-interaction task completion
- Structured multi-turn conversation management with message history
