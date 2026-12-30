# Ollama Python Examples

This project contains two Python examples that send chat requests to a local Ollama model using Ollama's OpenAI-compatible API:

- `01_single_prompt/hello_ai.py` sends one prompt and prints the response.
- `02_add_assistant/assistant.py` starts an interactive chat loop. Enter `exit` or `quit` to stop it.

## 1. Install and start Ollama

Install Ollama for macOS from [ollama.com/download](https://ollama.com/download), or with Homebrew:

```bash
brew install ollama
```

Start Ollama by opening the Ollama app. Alternatively, run the server in a terminal and leave it running:

```bash
ollama serve
```

If the Ollama app is already running, do not start a second server.

## 2. Download a model

In another terminal, download a model. This example uses `llama3.2`:

```bash
ollama pull llama3.2
ollama list
```

Use the model name shown by `ollama list` in the configuration below.

## 3. Set up Python

Run these commands from the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install openai python-dotenv
python -m pip install fastmcp
```

The virtual environment only needs to be created once. Activate it with `source .venv/bin/activate` whenever you open a new terminal for this project.

## 4. Configure the Ollama connection

Create or update the `.env` file in the project root with:

```dotenv
BASE_URL=http://localhost:11434/v1
API_KEY=ollama
MODEL=llama3.2
```

`MODEL` must match the model you pulled. `API_KEY=ollama` is a placeholder required by the OpenAI Python client; it is not an Ollama account key. The `.env` file is excluded from Git.

## 5. Run the examples

Run either command from the project root while Ollama is running and the virtual environment is active:

```bash
python 01_single_prompt/hello_ai.py
python 02_add_assistant/assistant.py
```

In VS Code, select the project's `.venv` interpreter with **Python: Select Interpreter** so Pylance can resolve `openai`, `dotenv`, and `fastmcp`.

## 6. Install project dependencies

The core dependencies used by the lessons are:

- `openai` - Sends chat requests through the Ollama-compatible API.
- `python-dotenv` - Loads values from `.env`.
- `numpy` - Supports vector and similarity operations in the RAG examples.
- `fastmcp` - Provides the MCP server and client framework used in the MCP lesson.

Install all of them in the active virtual environment:

```bash
python -m pip install openai python-dotenv numpy fastmcp
```

The virtual environment should remain active for all Python commands.

## 7. Run the project lessons

Run an example from the project root:

```bash
python 01_single_prompt/hello_ai.py
python 02_add_assistant/assistant.py
python 03_add_memory/assistant.py
python 08_first_ai_agent/assistant.py
```

For test scripts, run them from the project root so imports and relative paths resolve correctly:

```bash
python 07_rag/test_retriever.py
python 08_first_ai_agent/test_planner.py
```

The `09_mcp` folder is the MCP lesson area. It is ready for MCP server, client, and agent implementation. Do not run it as a finished application until `mcp_server.py` and `mcp_client.py` contain their MCP setup.

## Troubleshooting

- **Connection refused:** Start Ollama and confirm it is available at `http://localhost:11434`.
- **Model not found:** Run `ollama list` and make sure `.env`'s `MODEL` exactly matches an installed model; use `ollama pull <model-name>` to download it.
- **Import could not be resolved:** Activate `.venv`, install the Python packages above, and select `.venv` as the VS Code interpreter.
