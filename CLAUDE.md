# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Interactive CLI chatbot that uses the Groq API to provide an IT automation assistant. Single-file Python application with conversation history management.

## Running

```bash
# Activate the virtual environment
source .venv/Scripts/activate   # Git Bash / Linux-style shells
# or: .venv\Scripts\activate    # PowerShell

# Run the chatbot
python main.py
```

Type `exit` to quit the session.

## Environment

Requires a `.env` file (gitignored) with:
- `GROQ_API_KEY` — Groq API key
- `MODEL_NAME` — Groq model identifier (e.g., `llama-3.3-70b-versatile`)

Dependencies are installed in `.venv` (Python 3.13): `groq`, `python-dotenv`.

## Architecture

`main.py` contains the entire application:
- Loads config from `.env` via `python-dotenv`
- Initializes a `Groq` client
- Runs a REPL loop: reads user input, sends to Groq chat completions, prints the response
- Maintains a `messages` list with a system prompt (IT automation assistant) and rolling conversation history, trimmed to `MAX_HISTORY` (10) most recent messages while always preserving the system prompt