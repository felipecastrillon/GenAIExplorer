# Agent2 Memory Management - Quick Start Guide

## What You Just Built

A sophisticated AI agent with **four types of memory** based on cognitive architecture principles:

1. **Working Memory** (ADK InMemoryMemoryService)
   - Remembers current session information
   - Tools: `remember_user_info`, `recall_user_info`, etc.

2. **Episodic Memory** (JSON file)
   - Stores reflections from past conversations
   - File: `data/episodic_memory.json`

3. **Semantic Memory** (Vertex AI RAG)
   - Retrieves knowledge from documents
   - Tool: `retrieve_knowledge`

4. **Procedural Memory** (Text file)
   - Behavioral guidelines that evolve over time
   - File: `config/procedural_memory.txt`

## Quick Start (5 minutes)

### 1. Install Dependencies

```bash
cd agent2_memory_mgmt
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Set Up Knowledge Base (Optional)

To enable semantic memory:

```bash
# Add documents to data/knowledge_base/
# Then run:
python memory/setup_corpus.py
```

This creates a Vertex AI RAG corpus and uploads your documents.

### 3. Run the Agent

```bash
adk web
```

Then open http://localhost:4200

## Try It Out

### Test Working Memory

```
You: My name is Alice and I love pizza
Agent: [Uses remember_user_info to store this]

You: What's my name?
Agent: Your name is Alice

You: What do I love?
Agent: You love pizza
```

### Test Semantic Memory (if RAG configured)

```
You: What information do you have in your knowledge base?
Agent: [Uses retrieve_knowledge tool to search RAG corpus]
```

### Check Memory Status

The agent shows memory status on startup:
- ✓ Working Memory: Active
- ✓ Episodic Memory: X reflections stored
- ✓ Semantic Memory: RAG corpus configured
- ✓ Procedural Memory: Loaded

## Project Structure

```
agent2_memory_mgmt/
├── agent.py                    # Main agent (unified memory system)
├── memory/
│   ├── setup_corpus.py         # RAG corpus initialization
│   ├── episodic_memory.py      # Past conversation storage
│   ├── semantic_memory.py      # RAG tool creation
│   ├── procedural_memory.py    # Guidelines management
│   └── memory_system.py        # Unified memory manager ⭐
├── tools/
│   └── memory_tools.py         # Working memory tools
├── config/
│   └── procedural_memory.txt   # Behavioral rules
├── data/
│   ├── episodic_memory.json    # Conversation reflections
│   └── knowledge_base/         # Documents for RAG
└── README.md                   # Full documentation
```

## What Each Memory Type Does

### Working Memory (Session State)
```python
# Automatically managed by ADK
# Stores info during current session only
# Accessible via tool_context.state
```

### Episodic Memory (Past Conversations)
```json
{
  "reflections": [
    {
      "id": "conv_20250113_001",
      "context_tags": ["user_preferences", "name"],
      "conversation_summary": "User shared name and preferences",
      "what_worked": "Storing info proactively",
      "what_to_avoid": "N/A"
    }
  ]
}
```

### Semantic Memory (Knowledge Base)
```python
# Vertex AI RAG Engine
# Retrieves relevant document chunks
# Tool: retrieve_knowledge
```

### Procedural Memory (Guidelines)
```
1. Always be helpful and polite
2. Store user info when shared
3. Cite sources when using knowledge base
... (up to 10 guidelines)
```

## Next Steps

### Add Knowledge Documents

1. Put PDFs, TXT, or MD files in `data/knowledge_base/`
2. Run `python memory/setup_corpus.py`
3. Ask the agent questions about your documents

### Manually Add Episodic Memory

Edit `data/episodic_memory.json`:
```json
{
  "reflections": [
    {
      "id": "conv_manual_001",
      "timestamp": "2025-01-13T10:00:00Z",
      "context_tags": ["example", "test"],
      "conversation_summary": "Manual test entry",
      "what_worked": "Testing the system",
      "what_to_avoid": "N/A",
      "conversation": "This is a test"
    }
  ]
}
```

### Customize Procedural Rules

Edit `config/procedural_memory.txt` to add your own guidelines.

## Troubleshooting

### Semantic Memory Disabled

If you see "Semantic memory disabled":
1. Run `python memory/setup_corpus.py`
2. Add documents to `data/knowledge_base/`
3. Restart the agent

### RAG Quota Errors

If corpus setup fails with quota errors:
- Request quota increase: https://cloud.google.com/vertex-ai/docs/quotas
- Focus on `text-embedding-004` model quota

## Advanced: Dynamic Instructions

The agent can build dynamic instructions based on user queries. This is automatically done in `memory_system.py`:

```python
memory_system.build_dynamic_instruction(user_query="...")
# Returns instruction with relevant episodic memories
```

## Learn More

- Full README: `README.md`
- Implementation Plan: `../specs/adk-agent2_memory_mgmt-plan.md`
- ADK RAG Sample: https://github.com/google/adk-samples/tree/main/python/agents/RAG
- Agentic Memory: https://github.com/ALucek/agentic-memory

## Summary

You've built a complete memory agent with:
- ✅ 4 types of memory (working, episodic, semantic, procedural)
- ✅ Vertex AI RAG for knowledge retrieval
- ✅ JSON-based episodic storage
- ✅ Simple file-based procedural rules
- ✅ ADK native conversation management
- ✅ Zero infrastructure (no databases to manage!)

**Ready to chat with your memory-enabled agent!** 🚀
