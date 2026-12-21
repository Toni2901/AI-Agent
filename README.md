# AI Code Agent

A CLI-based agentic AI assistant built with Python, [uv](https://docs.astral.sh/uv/), and [OpenRouter](https://openrouter.ai/).

## Features

- Reads and navigates directory structure
- Reads and updates code files
- Runs Python files to verify changes and debug errors
- Searches for items or words in files
- Deletes files by filename or extensions

## Prerequisites

- Python 3.10+
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- An OpenRouter API key

## Setup

1. Clone the repository:
   ```sh
   git clone <repo-url>
   cd <project-folder>
   ```

2. Configure environment variables:
   Create a `.env` file in the root directory:
   ```env
   OPENROUTER_API_KEY=your_api_key_here
   ```

3. Install dependencies:
   ```sh
   uv sync
   ```

## Usage

Run the agent via `uv run` by passing a prompt:

```sh
uv run main.py "fix my calculator app, it's not starting correctly"
```