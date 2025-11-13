# Agent2 Memory Management - ADK Agent with Four Types of Memory

An intelligent AI agent implementing cognitive architecture principles with four types of memory: Working, Episodic, Semantic, and Procedural.

## Overview

This agent demonstrates sophisticated memory capabilities inspired by cognitive science:

- **Working Memory**: Current conversation context (ADK's InMemoryMemoryService)
- **Episodic Memory**: Past conversation reflections and learnings (JSON file)
- **Semantic Memory**: Factual knowledge retrieval (Vertex AI RAG Engine)
- **Procedural Memory**: Behavioral guidelines that evolve over time (text file)

## Architecture

Based on the [ADK RAG sample](https://github.com/google/adk-samples/tree/main/python/agents/RAG) with additional memory layers.

## Setup

### Prerequisites

- Python 3.10+
- Google Cloud account with Vertex AI enabled
- `gcloud` CLI authenticated

### Installation

1. **Create virtual environment:**
```bash
cd agent2_memory_mgmt
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Authenticate with Google Cloud:**
```bash
gcloud auth application-default login
```

4. **Set up RAG corpus (first time only):**
```bash
python memory/setup_corpus.py
```

This will:
- Create a Vertex AI RAG corpus for your knowledge base
- Upload documents from `data/knowledge_base/`
- Update `.env` with the corpus resource name

5. **Add knowledge documents (optional):**
```bash
# Add PDF, TXT, MD, or other documents to:
data/knowledge_base/

# Then run setup again to upload them:
python memory/setup_corpus.py
```

## Running the Agent

### With ADK Web UI

```bash
adk web
```

Then open http://localhost:4200 in your browser.

### With ADK CLI

```bash
adk run
```

## Memory Systems

### 1. Working Memory (Phase 2)
- Handled automatically by ADK's InMemoryMemoryService
- Stores session state and conversation history
- Accessible via `tool_context.state` in tools

### 2. Episodic Memory (Phase 3)
- Stores reflections from past conversations
- File: `data/episodic_memory.json`
- Retrieves similar experiences to inform current responses

### 3. Semantic Memory (Phase 4)
- Retrieves factual knowledge using Vertex AI RAG
- Corpus managed by Vertex AI RAG Engine
- Agent uses `retrieve_knowledge` tool automatically

### 4. Procedural Memory (Phase 5)
- Behavioral guidelines in `config/procedural_memory.txt`
- Can be manually edited or updated by LLM
- Evolves based on episodic learnings

## Project Structure

```
agent2_memory_mgmt/
├── agent.py                    # Main ADK agent
├── memory/
│   ├── setup_corpus.py         # RAG corpus initialization
│   ├── episodic_memory.py      # Episodic memory (Phase 3)
│   ├── semantic_memory.py      # Semantic memory (RAG tool)
│   ├── procedural_memory.py    # Procedural memory (Phase 5)
│   └── memory_system.py        # Unified memory manager (Phase 6)
├── tools/
│   └── memory_tools.py         # Custom tools for memory operations
├── config/
│   └── procedural_memory.txt   # Behavioral guidelines
├── data/
│   ├── episodic_memory.json    # Past conversation reflections
│   └── knowledge_base/         # Documents for RAG corpus
├── requirements.txt
├── .env
└── README.md
```

## Development Status

- [x] **Phase 1**: Foundation setup with RAG
- [ ] **Phase 2**: Working memory implementation
- [ ] **Phase 3**: Episodic memory (JSON file)
- [ ] **Phase 4**: Semantic memory integration
- [ ] **Phase 5**: Procedural memory evolution
- [ ] **Phase 6**: Full memory system integration

## Example Interactions

### Knowledge Retrieval (Semantic Memory)
```
User: What are the key concepts in the uploaded documents?
Agent: [Uses retrieve_knowledge tool to search RAG corpus]
       [Provides answer with citations]
```

### Conversation Context (Working Memory)
```
User: My name is Alice
Agent: Nice to meet you, Alice!
User: What's my name?
Agent: Your name is Alice.
```

### Past Experience (Episodic Memory - Phase 3)
```
User: [Asks similar question to previous conversation]
Agent: [Recalls past experience and applies learned strategies]
```

## Configuration

Edit `.env` to customize:

- `EPISODIC_RETRIEVAL_LIMIT`: Number of past conversations to retrieve
- `SEMANTIC_TOP_K`: Number of knowledge chunks to retrieve
- `SEMANTIC_DISTANCE_THRESHOLD`: Similarity threshold for retrieval
- `PROCEDURAL_UPDATE_INTERVAL`: How often to update behavioral rules

## Troubleshooting

### RAG Corpus Quota Errors

If you see quota exceeded errors when running `setup_corpus.py`:

1. This is common for new Google Cloud projects
2. Request a quota increase: https://cloud.google.com/vertex-ai/docs/quotas
3. Focus on the `text-embedding-004` model quota

### No RAG_CORPUS Set

If semantic memory is disabled:

1. Run `python memory/setup_corpus.py`
2. Verify `.env` has `RAG_CORPUS` set
3. Check that documents are in `data/knowledge_base/`

## References

- [ADK RAG Sample](https://github.com/google/adk-samples/tree/main/python/agents/RAG)
- [Agentic Memory Notebook](https://github.com/ALucek/agentic-memory)
- [CoALA Paper](https://arxiv.org/pdf/2309.02427)
- [ADK Documentation](https://google.github.io/adk-docs/)

## License

Apache 2.0 - See LICENSE file
