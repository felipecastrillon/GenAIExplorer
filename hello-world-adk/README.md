# Hello World ADK Agent

A simple Hello World agent built with Google's Agent Development Kit (ADK).

## Features

- Greet people by name
- Tell the current time
- Demonstrates basic ADK agent structure

## Setup

This agent is configured to use **Vertex AI** with project `felipe-sandbox-354619`.

1. Authenticate with Google Cloud:
```bash
gcloud auth application-default login
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the agent with ADK Web UI:
```bash
adk web
```

**Note:** The `.env` file already contains the Vertex AI configuration. No API key is needed!

## Agent Structure

- `agent.py`: Main agent definition with tools
- `requirements.txt`: Python dependencies
- `.env`: Vertex AI configuration (project ID and settings)
- `README.md`: This file

## Vertex AI Configuration

The agent is configured to use Vertex AI with:
- **Project ID**: `felipe-sandbox-354619`
- **Location**: `us-central1`
- **Model**: `gemini-2.5-flash`

All configuration is in the `.env` file, so you don't need an API key!

## Tools

The agent has two simple tools:

1. **greet**: Greets a person by name
2. **get_current_time**: Returns the current date and time

## Usage

Once you run `adk web`, you can interact with the agent through the web interface at `http://localhost:4200`.

Try asking:
- "Hello, my name is Alice"
- "What time is it?"
- "Can you greet John?"
