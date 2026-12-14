# AI Coding Agent & Calculator Project

A lightweight, secure Python AI coding agent powered by the Google Gemini API (`google-genai`), capable of inspecting directory structures, reading file contents, creating/modifying files, and executing Python scripts. The project also includes a built-in expression-evaluating calculator module and comprehensive test suites.

---

## What It Does

- **AI Coding Agent (`main.py`)**: Interacts with Google Gemini models (with built-in fallback across multiple models such as `gemini-3.8-flash`, `gemini-3.5-flash-lite`, etc.) to plan and execute tasks using tool/function calling.
- **Secure Tool Execution (`functions/`)**:
  - `get_files_info`: Lists files and directories with sizes, constrained to the working directory.
  - `get_file_content`: Reads file contents (up to `MAX_CHARS` limit configured in `config.py`).
  - `write_file`: Creates or overwrites files and safely creates parent directories.
  - `run_python_file`: Executes Python scripts securely in a subprocess with custom arguments and timeouts.
- **Calculator Module (`calculator/`)**: A modular infix expression evaluator supporting basic arithmetic (`+`, `-`, `*`, `/`) with precedence rules and JSON output rendering.

---

## Project Structure

```text
aiagent/
|-- .env                  # Environment variables (GEMINI_API_KEY)
|-- .gitignore            # Git ignore rules
|-- .python-version       # Python version specification (3.13)
|-- pyproject.toml        # Project metadata and dependencies (managed by uv)
|-- uv.lock               # Pinned dependencies lockfile
|-- config.py             # Global configuration (e.g. MAX_CHARS = 10000)
|-- main.py               # Main CLI entry point for the AI coding agent
|-- tests.py              # Test script verifying tool functionality
|-- functions/            # AI Agent tool implementations & schemas
|   |-- call_function.py  # Dispatcher routing function calls
|   |-- get_file_content.py# Read file contents safely
|   |-- get_files_info.py # Directory listing with metadata
|   |-- run_python_file.py# Subprocess execution for Python scripts
|   \-- write_file.py     # File creation and writing utility
|-- calculator/           # Example calculator application
|   |-- lorem.txt         # Sample file for file-read demonstrations
|   |-- main.py           # Calculator CLI entry point
|   |-- tests.py          # Unit tests for the calculator
|   \-- pkg/              # Core calculator package
|       |-- calculator.py # Infix arithmetic evaluator
|       \-- render.py     # Formats evaluation results into JSON
\-- src/
    \-- aiagent/
        \-- __init__.py   # AI Agent package entry point
```

---

## Setup with uv

This project uses [uv](https://github.com/astral-sh/uv) for fast and reliable Python package and virtual environment management.

### Prerequisites

Install `uv` if you haven't already:

- **macOS / Linux**:
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```
- **Windows (PowerShell)**:
  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```
- **Alternative (via pip)**:
  ```bash
  pip install uv
  ```

### Installation Steps

1. **Clone or navigate to the repository directory**:
   ```bash
   cd aiagent
   ```

2. **Sync and install project dependencies**:
   `uv` will automatically read `.python-version` (Python 3.13) and `pyproject.toml`, create the virtual environment (`.venv`), and install all dependencies:
   ```bash
   uv sync
   ```

3. **Activate the virtual environment**:
   - **macOS / Linux**:
     ```bash
     source .venv/bin/activate
     ```
   - **Windows (Command Prompt)**:
     ```cmd
     .venv\Scripts\activate.bat
     ```
   - **Windows (PowerShell)**:
     ```powershell
     .venv\Scripts\Activate.ps1
     ```

   *(Alternatively, you can prefix commands with `uv run`, e.g., `uv run python main.py "..."`)*

---

## Environment Variables

The agent requires access to the Google Gemini API. Configure this via a `.env` file in the project root:

1. Create a `.env` file in the root directory:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```
2. The project uses `python-dotenv` in `main.py` to automatically load this variable upon startup.

---

## Usage Examples

### 1. Running the AI Coding Agent (`main.py`)

Run the agent from the command line by providing a natural language instruction:

```bash
python main.py "List all files in the calculator directory"
```

Or using `uv run`:
```bash
uv run main.py "Inspect calculator/pkg/calculator.py and explain what it does"
```

#### Verbose Mode
Use the `--verbose` flag to view token usage metadata (prompt tokens, candidate tokens) and function call invocations:

```bash
python main.py --verbose "Read calculator/lorem.txt and write a summary to summary.txt"
```

### 2. Running the Calculator Module (`calculator/main.py`)

The repository includes a sample calculator tool capable of evaluating infix arithmetic expressions:

```bash
python calculator/main.py "3 + 5 * 2"
```

**Output:**
```json
{
  "expression": "3 + 5 * 2",
  "result": 13
}
```

Additional examples:
```bash
python calculator/main.py "10 / 2 + 7"
python calculator/main.py "2 * 3 - 8 / 2 + 5"
```

### 3. Running Tests

#### Run Tool Integration Tests
Tests the file-system and execution tools:
```bash
python tests.py
```

#### Run Calculator Unit Tests
Runs the `unittest` test suite covering operator precedence, nested expressions, and error handling:
```bash
python calculator/tests.py
```
Or via `unittest` discovery:
```bash
python -m unittest discover -s calculator
```
