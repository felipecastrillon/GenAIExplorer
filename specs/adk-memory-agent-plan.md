# ADK Agent with Agentic Memory - Implementation Plan (Development Focus)

## Overview

This document outlines the plan for building a Google ADK agent with four types of memory systems based on cognitive architecture principles: Working Memory, Episodic Memory, Semantic Memory, and Procedural Memory.

**Focus:** Local development environment using lightweight tools and ADK native features.

**Reference Materials:**
- Agentic Memory Notebook: https://github.com/ALucek/agentic-memory/blob/main/agentic_memory.ipynb
- CoALA Paper: [Cognitive Architectures for Language Agents](https://arxiv.org/pdf/2309.02427)
- Existing ADK Agent: `agent1-hello-world/`

---

## Key Implementation Decisions

### 1. Semantic Memory: Vertex AI RAG Engine ✅
**Why:** Use ADK's built-in RAG capabilities (following ADK RAG sample)
**Reference:** https://github.com/google/adk-samples/tree/main/python/agents/RAG
- Uses `VertexAiRagRetrieval` tool from ADK
- Corpus created at startup using Vertex AI RAG API
- Managed embeddings (text-embedding-004)
- Enterprise-grade retrieval with built-in ranking
- No custom vector DB needed for semantic memory

### 2. Episodic Memory Storage: JSON File ✅
**Why:** Simple, readable, easy to debug
- Store conversation reflections in `episodic_memory.json`
- Each entry contains: conversation, context_tags, summary, what_worked, what_to_avoid
- Linear search is fine for development (not many conversations)
- Easy to inspect and edit manually
- No database needed for episodic memory

### 3. Working Memory: ADK's InMemoryMemoryService ✅
**Why:** Leverage ADK's built-in conversation management
- ADK automatically handles message history
- Use `tool_context.state` for session variables
- No manual conversation tracking needed
- Native integration with ADK lifecycle

### 4. Procedural Memory: Text File ✅
**Why:** Simple, human-editable behavioral rules
- Store guidelines in `config/procedural_memory.txt`
- Can be manually edited for quick iterations
- LLM updates periodically based on learnings
- No database overhead

### 5. Conversation Lifecycle: ADK Native Management ✅
**Why:** Don't reinvent the wheel
- ADK manages conversation flow automatically
- Native session management
- Built-in message history tracking
- Focus on enriching prompts with memories, not managing conversations

**Architecture Philosophy:**
- Use Vertex AI RAG Engine for semantic memory (knowledge retrieval)
- Use simple files for episodic and procedural memory (development simplicity)
- Let ADK handle conversation engine and working memory

---

## Memory Types: Conceptual Overview

### 1. Working Memory
**What it is:** The active conversation context and immediate information being processed.

**In Practice:**
- Stores current conversation messages and state
- Maintains immediate task/goal parameters
- Provides context for current decision-making

**Implementation Approach:**
- Use ADK's **InMemoryMemoryService** for session state
- Leverage ADK's native conversation lifecycle management
- Use `tool_context.state` for session-scoped variables
- ADK automatically manages message history and context

---

### 2. Episodic Memory
**What it is:** Historical conversations and their learned takeaways.

**In Practice:**
- Stores past conversation experiences
- Extracts reflections from each conversation (what worked, what to avoid, context tags)
- Retrieves similar past conversations to inform current responses

**Implementation Approach:**
- Use an LLM to generate reflections after conversations
- **Storage: Simple JSON file** (`data/episodic_memory.json`)
- Linear search through reflections (keyword matching on context_tags and summary)
- Dynamically inject relevant past experiences into system prompts
- No database needed - just read/write JSON

**Reflection Schema:**
```python
{
    "id": string,                        # Unique conversation ID
    "timestamp": string,                 # When conversation occurred
    "conversation": string,              # Full conversation text
    "context_tags": list[string],        # 2-4 keywords for matching
    "conversation_summary": string,       # One-sentence summary
    "what_worked": string,               # Effective strategies
    "what_to_avoid": string              # Pitfalls to avoid
}
```

**File Example:**
```json
{
  "reflections": [
    {
      "id": "conv_20250113_001",
      "timestamp": "2025-01-13T10:30:00Z",
      "context_tags": ["user_preferences", "name_recall"],
      "conversation_summary": "User shared their name and food preferences",
      "what_worked": "Storing preferences in session state",
      "what_to_avoid": "N/A",
      "conversation": "Full conversation text..."
    }
  ]
}
```

---

### 3. Semantic Memory
**What it is:** Factual knowledge base separate from experiences.

**In Practice:**
- Stores documents, facts, and domain knowledge
- Implements RAG (Retrieval Augmented Generation)
- Grounds responses in factual information

**Implementation Approach (Using ADK RAG Sample Pattern):**
- Use **Vertex AI RAG Engine** (following https://github.com/google/adk-samples/tree/main/python/agents/RAG)
- Create RAG corpus at startup using `vertexai.preview.rag`
- Upload documents to corpus (PDFs, text files, etc.)
- Use ADK's `VertexAiRagRetrieval` tool for retrieval
- Managed embeddings via `text-embedding-004`
- Agent automatically retrieves relevant chunks using the tool

**Key Components:**
```python
from google.adk.tools.retrieval.vertex_ai_rag_retrieval import VertexAiRagRetrieval
from vertexai.preview import rag

# Create RAG retrieval tool
ask_vertex_retrieval = VertexAiRagRetrieval(
    name='retrieve_knowledge',
    description='Retrieve factual knowledge from the knowledge base',
    rag_resources=[rag.RagResource(rag_corpus=corpus_name)],
    similarity_top_k=10,
    vector_distance_threshold=0.6,
)
```

**Corpus Creation at Startup:**
- Create corpus using `rag.create_corpus()` or get existing
- Upload documents using `rag.upload_file()`
- Store corpus name in `.env` file

---

### 4. Procedural Memory
**What it is:** The core rules, skills, and operational guidelines.

**In Practice:**
- Persistent instructions that shape agent behavior
- Guidelines learned and accumulated over time
- The "how to interact" rulebook

**Implementation Approach:**
- Maintain a persistent text file with agent guidelines
- Update guidelines based on episodic learnings
- Include procedural rules in system prompt
- Periodically refine rules using LLM analysis of accumulated feedback

---

## Technical Architecture (Development-Focused)

### Technology Stack

**Core Framework:**
- Google ADK (Agent Development Kit)
- Python 3.10+

**Model:**
- Gemini 2.5 Flash (via Vertex AI)
- No API key needed (using existing Vertex AI setup)

**Memory Components:**
1. **Working Memory:** ADK's InMemoryMemoryService (built-in)
2. **Episodic Memory:** JSON file (`data/episodic_memory.json`)
3. **Semantic Memory:** Vertex AI RAG Engine (managed service)
4. **Procedural Memory:** Text file (`config/procedural_memory.txt`)

**Why This Architecture:**
- **No custom vector DB needed** - Vertex AI RAG handles all embeddings and retrieval
- **Simple file storage** - JSON for episodic, text for procedural
- **ADK native** - Leverage built-in tools and services
- **Minimal dependencies** - Just ADK and Vertex AI SDK
- **Easy debugging** - Files are human-readable

**Key Services Used:**
- **Vertex AI RAG Engine** - Managed corpus, embeddings, retrieval
- **ADK's InMemoryMemoryService** - Session state management
- **File System** - Simple persistence for reflections and rules

---

## Implementation Phases

### Phase 1: Foundation Setup

**Goals:**
- Set up project structure
- Create RAG corpus at startup
- Implement basic ADK agent with RAG

**Tasks:**
1. Create new agent directory structure
2. Install dependencies:
   - `google-adk`
   - `google-cloud-aiplatform`
   - `python-dotenv`
   - `vertexai`
3. Create corpus setup script (based on ADK RAG sample)
4. Initialize RAG corpus and upload sample documents
5. Create basic ADK agent with VertexAiRagRetrieval tool
6. Test Vertex AI connectivity

**Implementation (Corpus Setup):**
```python
# memory/setup_corpus.py
from vertexai.preview import rag
from google.auth import default
from dotenv import load_dotenv, set_key
import vertexai
import os

load_dotenv()

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")
CORPUS_DISPLAY_NAME = "memory_agent_knowledge_base"

def initialize_vertex_ai():
    credentials, _ = default()
    vertexai.init(project=PROJECT_ID, location=LOCATION, credentials=credentials)

def create_or_get_corpus():
    """Create new corpus or get existing one"""
    embedding_model_config = rag.EmbeddingModelConfig(
        publisher_model="publishers/google/models/text-embedding-004"
    )

    # Check for existing corpus
    existing_corpora = rag.list_corpora()
    for corpus in existing_corpora:
        if corpus.display_name == CORPUS_DISPLAY_NAME:
            print(f"Found existing corpus: {corpus.name}")
            return corpus

    # Create new corpus
    corpus = rag.create_corpus(
        display_name=CORPUS_DISPLAY_NAME,
        description="Knowledge base for memory agent",
        embedding_model_config=embedding_model_config,
    )
    print(f"Created new corpus: {corpus.name}")

    # Save corpus name to .env
    set_key(".env", "RAG_CORPUS", corpus.name)

    return corpus

def upload_document(corpus_name, file_path, display_name):
    """Upload document to corpus"""
    rag_file = rag.upload_file(
        corpus_name=corpus_name,
        path=file_path,
        display_name=display_name,
        description=f"Knowledge document: {display_name}"
    )
    print(f"Uploaded {display_name} to corpus")
    return rag_file

if __name__ == "__main__":
    initialize_vertex_ai()
    corpus = create_or_get_corpus()

    # Upload documents from data/knowledge_base/
    # (Add your documents here at startup)
```

**Deliverables:**
- Working ADK agent with RAG retrieval
- RAG corpus created in Vertex AI
- Sample documents uploaded
- Project dependencies installed

---

### Phase 2: Working Memory Implementation (ADK Native)

**Goals:**
- Use ADK's InMemoryMemoryService
- Leverage ADK's conversation lifecycle
- Store session state

**Tasks:**
1. Initialize InMemoryMemoryService
2. Use tool_context.state for session variables
3. Let ADK handle conversation history automatically
4. Test multi-turn conversations

**Implementation Details:**
```python
from google.adk.memory import InMemoryMemoryService

# Initialize ADK's built-in memory service
memory_service = InMemoryMemoryService()

# In your tool functions, use tool_context
def remember_preference(preference: str, value: str, tool_context) -> str:
    """Store user preference in session state"""
    if 'user_preferences' not in tool_context.state:
        tool_context.state['user_preferences'] = {}

    tool_context.state['user_preferences'][preference] = value
    return f"I'll remember that your {preference} is {value}"

def recall_preference(preference: str, tool_context) -> str:
    """Retrieve user preference from session state"""
    prefs = tool_context.state.get('user_preferences', {})
    return prefs.get(preference, "I don't have that information")
```

**Key Points:**
- ADK automatically manages message history
- Use `tool_context.state` dictionary for session-scoped data
- No need to manually track conversation - ADK does this
- InMemoryMemoryService only persists during session (not across restarts)

**Testing:**
- User can have multi-turn conversation
- Session state persists within conversation
- Preferences stored and retrieved correctly

---

### Phase 3: Episodic Memory Implementation

**Goals:**
- Store conversation reflections
- Retrieve similar past conversations
- Inject episodic memories into prompts

**Tasks:**

1. **Create Reflection Generation Tool**
   ```python
   def generate_reflection(conversation: str) -> dict:
       """Use Gemini to analyze conversation and extract learnings"""
       # Prompt engineering to extract:
       # - context_tags
       # - conversation_summary
       # - what_worked
       # - what_to_avoid
   ```

2. **Set Up Episodic Memory File Storage**
   ```python
   # memory/episodic_memory.py
   import json
   import os
   from datetime import datetime
   from typing import List, Dict, Optional

   EPISODIC_MEMORY_FILE = "data/episodic_memory.json"

   def init_episodic_memory():
       """Initialize episodic memory file if it doesn't exist"""
       if not os.path.exists(EPISODIC_MEMORY_FILE):
           os.makedirs(os.path.dirname(EPISODIC_MEMORY_FILE), exist_ok=True)
           with open(EPISODIC_MEMORY_FILE, 'w') as f:
               json.dump({"reflections": []}, f, indent=2)

   def store_episodic_memory(reflection: dict):
       """Store conversation reflection in JSON file"""
       init_episodic_memory()

       # Load existing reflections
       with open(EPISODIC_MEMORY_FILE, 'r') as f:
           data = json.load(f)

       # Add new reflection with timestamp and ID
       reflection_entry = {
           "id": f"conv_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
           "timestamp": datetime.now().isoformat(),
           **reflection
       }
       data["reflections"].append(reflection_entry)

       # Save back to file
       with open(EPISODIC_MEMORY_FILE, 'w') as f:
           json.dump(data, f, indent=2)

       print(f"Stored episodic memory: {reflection_entry['id']}")
   ```

3. **Implement Memory Retrieval (Simple Keyword Matching)**
   ```python
   def retrieve_episodic_memory(query: str, limit: int = 3) -> List[Dict]:
       """Retrieve relevant past conversations using keyword matching"""
       init_episodic_memory()

       # Load reflections
       with open(EPISODIC_MEMORY_FILE, 'r') as f:
           data = json.load(f)

       reflections = data.get("reflections", [])

       # Simple keyword matching on context_tags and summary
       query_lower = query.lower()
       scored_reflections = []

       for reflection in reflections:
           score = 0
           # Check context_tags
           for tag in reflection.get("context_tags", []):
               if tag.lower() in query_lower:
                   score += 2

           # Check summary
           if query_lower in reflection.get("conversation_summary", "").lower():
               score += 1

           if score > 0:
               scored_reflections.append((score, reflection))

       # Sort by score and return top matches
       scored_reflections.sort(reverse=True, key=lambda x: x[0])
       return [ref for score, ref in scored_reflections[:limit]]
   ```

4. **Create Dynamic System Prompt**
   ```python
   def create_episodic_prompt(query: str, base_prompt: str) -> str:
       """Inject episodic memories into system prompt"""
       memory = retrieve_episodic_memory(query)
       return f"""
       {base_prompt}

       You recall a similar past conversation:
       Summary: {memory['conversation_summary']}
       What worked well: {memory['what_worked']}
       What to avoid: {memory['what_to_avoid']}

       Use this experience to inform your response.
       """
   ```

5. **Add Conversation End Hook**
   - Detect conversation end (timeout, explicit end command)
   - Generate reflection
   - Store in episodic memory database

**Testing:**
- Have conversation about user preferences
- End conversation and verify reflection is stored
- Start new conversation with similar topic
- Verify agent recalls and uses past experience

---

### Phase 4: Semantic Memory Implementation (Vertex AI RAG)

**Goals:**
- Integrate Vertex AI RAG Engine for knowledge retrieval
- Add VertexAiRagRetrieval tool to agent
- Ground agent responses in knowledge base

**Tasks:**

1. **Create RAG Retrieval Tool (following ADK RAG sample)**
   ```python
   # memory/semantic_memory.py
   import os
   from google.adk.tools.retrieval.vertex_ai_rag_retrieval import VertexAiRagRetrieval
   from vertexai.preview import rag
   from dotenv import load_dotenv

   load_dotenv()

   def create_rag_retrieval_tool():
       """Create Vertex AI RAG retrieval tool"""
       rag_corpus = os.environ.get("RAG_CORPUS")

       if not rag_corpus:
           print("Warning: RAG_CORPUS not set. Semantic memory disabled.")
           return None

       retrieve_knowledge = VertexAiRagRetrieval(
           name='retrieve_knowledge',
           description=(
               'Use this tool to retrieve factual knowledge from the knowledge base. '
               'Only use when the user asks specific questions about topics in the corpus.'
           ),
           rag_resources=[
               rag.RagResource(rag_corpus=rag_corpus)
           ],
           similarity_top_k=10,
           vector_distance_threshold=0.6,
       )

       return retrieve_knowledge
   ```

2. **Add RAG Tool to Agent**
   ```python
   # agent.py
   from google.adk import Agent
   from memory.semantic_memory import create_rag_retrieval_tool

   # Build tools list
   tools = []

   # Add RAG retrieval tool
   rag_tool = create_rag_retrieval_tool()
   if rag_tool:
       tools.append(rag_tool)

   # Create agent with RAG capabilities
   root_agent = Agent(
       model='gemini-2.5-flash',
       name='memory_agent',
       description='Agent with semantic, episodic, and procedural memory',
       instruction=build_instruction(),  # Dynamic instruction with memories
       tools=tools
   )
   ```

3. **Agent Automatically Uses RAG Tool**
   - Agent decides when to use `retrieve_knowledge` tool
   - Vertex AI RAG Engine handles:
     - Document chunking (done during upload)
     - Embedding generation (text-embedding-004)
     - Semantic similarity search
     - Ranking and re-ranking
   - Retrieved chunks are injected into context automatically
   - Agent generates response with citations

4. **Update Instruction for RAG Usage**
   ```python
   def build_instruction_with_rag():
       """Build instruction that guides RAG usage"""
       return """
       You are a helpful AI assistant with memory capabilities.

       You have access to a knowledge base via the retrieve_knowledge tool.
       Use this tool when users ask factual questions about topics in your
       knowledge base.

       When providing answers based on retrieved knowledge:
       - Always cite your sources
       - Be concise and accurate
       - Acknowledge if information is not available in the knowledge base
       """
   ```

**Testing:**
- Run corpus setup (from Phase 1) to populate knowledge base
- Ask factual questions about uploaded documents
- Verify agent uses retrieve_knowledge tool
- Check that agent provides accurate answers with citations
- Test with questions not in the corpus

---

### Phase 5: Procedural Memory Implementation

**Goals:**
- Maintain persistent behavioral guidelines
- Update rules based on episodic learnings
- Shape agent behavior over time

**Tasks:**

1. **Create Procedural Memory Storage**
   ```python
   # procedural_memory.txt
   # Contains up to 10 key behavioral guidelines
   # Updated periodically based on accumulated learnings
   ```

2. **Implement Guideline Management**
   ```python
   def load_procedural_memory() -> str:
       """Load current procedural guidelines"""
       with open("procedural_memory.txt", "r") as f:
           return f.read()

   def update_procedural_memory(
       what_worked: set[str],
       what_to_avoid: set[str]
   ):
       """Update guidelines based on accumulated episodic learnings"""
       current_guidelines = load_procedural_memory()

       # Use LLM to synthesize new guidelines
       prompt = f"""
       Current guidelines:
       {current_guidelines}

       New learnings:
       What worked: {what_worked}
       What to avoid: {what_to_avoid}

       Generate updated list of top 10 behavioral guidelines.
       """

       updated = llm.generate(prompt)

       with open("procedural_memory.txt", "w") as f:
           f.write(updated)
   ```

3. **Integrate into System Prompt**
   ```python
   def create_system_prompt() -> str:
       procedural_rules = load_procedural_memory()

       return f"""
       You are a helpful AI assistant with memory capabilities.

       Follow these behavioral guidelines:
       {procedural_rules}
       """
   ```

4. **Implement Periodic Updates**
   - After N conversations, trigger procedural memory update
   - Accumulate learnings from episodic reflections
   - Synthesize into refined guidelines

**Testing:**
- Start with basic guidelines
- Have multiple conversations with diverse scenarios
- Trigger procedural update
- Verify guidelines evolve and improve
- Test that agent behavior reflects updated rules

---

### Phase 6: Integration & Full Memory System (ADK-Native)

**Goals:**
- Combine all four memory types
- Leverage ADK's native conversation management
- Use ADK lifecycle hooks

**Tasks:**

1. **Create Unified Memory Manager (ADK-Integrated)**
   ```python
   from google.adk.memory import InMemoryMemoryService
   import chromadb

   class MemorySystem:
       def __init__(self):
           # ADK handles working memory natively
           self.adk_memory = InMemoryMemoryService()

           # ChromaDB for episodic and semantic
           self.chroma_client = chromadb.PersistentClient(path="./chroma_db")
           self.episodic_collection = self.chroma_client.get_or_create_collection("episodic_memory")
           self.semantic_collection = self.chroma_client.get_or_create_collection("knowledge_base")

           # Procedural memory is a file
           self.procedural_file = "config/procedural_memory.txt"

       def build_dynamic_instruction(self, user_query: str) -> str:
           """Build agent instruction enriched with memories"""
           # Load procedural rules
           with open(self.procedural_file, 'r') as f:
               procedural = f.read()

           # Retrieve episodic memory
           episodic_results = self.episodic_collection.query(
               query_texts=[user_query],
               n_results=1
           )
           episodic = episodic_results['metadatas'][0][0] if episodic_results['metadatas'] else None

           # Retrieve semantic knowledge
           semantic_results = self.semantic_collection.query(
               query_texts=[user_query],
               n_results=5
           )
           knowledge = "\n".join(semantic_results['documents'][0]) if semantic_results['documents'] else ""

           # Combine all memories into instruction
           instruction = f"""
           You are a helpful AI assistant with memory capabilities.

           Behavioral Guidelines:
           {procedural}

           {f"Relevant Past Experience: {episodic['summary']} - {episodic['what_worked']}" if episodic else ""}

           {f"Knowledge Context:\n{knowledge}" if knowledge else ""}

           Use these memories to inform your response.
           """
           return instruction
   ```

2. **Create ADK Agent Leveraging Native Features**
   ```python
   from google.adk import Agent

   memory_system = MemorySystem()

   # Tool functions automatically get tool_context from ADK
   def remember_fact(fact: str, category: str, tool_context) -> str:
       """Store user preference in working memory (ADK managed)"""
       # ADK manages this in session state automatically
       if 'facts' not in tool_context.state:
           tool_context.state['facts'] = {}
       tool_context.state['facts'][category] = fact
       return f"I'll remember: {fact}"

   # Define the ADK agent
   # ADK handles conversation lifecycle automatically
   root_agent = Agent(
       model='gemini-2.5-flash',
       name='memory_agent',
       description='An agent with four types of memory',
       instruction=memory_system.build_dynamic_instruction("general"),  # Will update per query
       tools=[
           remember_fact,
           # ... other tools
       ]
   )
   ```

3. **Leverage ADK's Conversation Lifecycle**
   ```python
   # ADK manages conversation lifecycle natively through:
   # - Automatic session management
   # - Message history tracking
   # - State persistence within session

   # Hook into conversation end to save episodic memory
   def on_conversation_end(session_id: str, tool_context):
       """Called when conversation ends - save to episodic memory"""
       # Get conversation from ADK's managed history
       conversation_text = format_conversation(tool_context.messages)

       # Generate reflection
       reflection = generate_reflection(conversation_text)

       # Store in ChromaDB
       memory_system.episodic_collection.add(
           documents=[reflection['conversation']],
           metadatas=[reflection],
           ids=[f"conv_{session_id}"]
       )

       # Optionally update procedural memory
       update_procedural_memory_if_needed()
   ```

4. **Key ADK Integration Points**
   - ADK manages working memory (message history, session state) automatically
   - Use `tool_context.state` for session-scoped variables
   - Conversation lifecycle is handled by ADK framework
   - Focus on integrating episodic/semantic/procedural memories into ADK's instruction system
   - Let ADK handle conversation flow, you handle memory enrichment

**Testing:**
- Run end-to-end conversation scenarios
- Verify all memory types are working together
- Test memory persistence across sessions
- Validate memory retrieval quality
- Performance testing (response times)

---

### Phase 7: ADK-Specific Enhancements

**Goals:**
- Leverage ADK features for memory management
- Create ADK tools for memory operations
- Integrate with ADK Web UI

**Tasks:**

1. **Create Memory Tools for Agent**
   ```python
   def remember_fact(fact: str, category: str) -> str:
       """Tool to explicitly store important information"""
       # Store in semantic memory
       memory_system.semantic_db.add_fact(fact, category)
       return f"I'll remember that: {fact}"

   def recall_past_conversation(topic: str) -> str:
       """Tool to explicitly recall past conversations"""
       # Query episodic memory
       memories = memory_system.episodic_db.retrieve(topic, limit=3)
       return format_memories(memories)

   # Add to agent tools
   root_agent = Agent(
       model='gemini-2.5-flash',
       name='memory_agent',
       tools=[
           remember_fact,
           recall_past_conversation,
           # ... other tools
       ]
   )
   ```

2. **Implement Memory Inspection Commands**
   - Create debug tools to view memory contents
   - Add commands to manually trigger memory operations
   - Build memory statistics and insights

3. **Integrate with ADK Web UI**
   - Display active memories in UI
   - Show retrieval process and sources
   - Add memory management controls

**Testing:**
- Test memory tools through ADK web interface
- Verify agent can explicitly use memory tools
- Test memory inspection and debugging features

---

## Project Structure (Simplified)

```
memory-agent/
├── agent.py                    # Main ADK agent definition
├── memory/
│   ├── __init__.py
│   ├── setup_corpus.py         # RAG corpus initialization
│   ├── episodic_memory.py      # Episodic: JSON file operations
│   ├── semantic_memory.py      # Semantic: Vertex AI RAG tool
│   ├── procedural_memory.py    # Procedural: Text file operations
│   └── memory_system.py        # Unified manager (integrates all)
├── tools/
│   ├── __init__.py
│   └── memory_tools.py         # ADK tools for memory operations
├── config/
│   └── procedural_memory.txt   # Behavioral rules (plain text)
├── data/
│   ├── episodic_memory.json    # Conversation reflections
│   └── knowledge_base/         # Documents to upload to RAG corpus
├── requirements.txt            # Python dependencies
├── .env                        # Vertex AI & RAG corpus configuration
└── README.md

Notes:
- No working_memory.py needed - ADK's InMemoryMemoryService handles this!
- No vector DB needed - Vertex AI RAG Engine is managed service
- Simple files for episodic and procedural memory
```

---

## Configuration & Settings (Development)

### Environment Variables (.env)

```bash
# Vertex AI Configuration (already set up)
GOOGLE_CLOUD_PROJECT=felipe-sandbox-354619
GOOGLE_CLOUD_LOCATION=us-central1

# RAG Corpus (auto-populated by setup_corpus.py)
RAG_CORPUS=projects/<project-number>/locations/us-central1/ragCorpora/<corpus-id>

# Memory Configuration
EPISODIC_MEMORY_FILE=data/episodic_memory.json
PROCEDURAL_MEMORY_FILE=config/procedural_memory.txt

# Memory Parameters
EPISODIC_RETRIEVAL_LIMIT=3
SEMANTIC_TOP_K=10
SEMANTIC_DISTANCE_THRESHOLD=0.6
PROCEDURAL_UPDATE_INTERVAL=10  # conversations
```

### Dependencies (requirements.txt)

```txt
# Core ADK and Google Cloud
google-adk>=0.1.0
google-cloud-aiplatform>=1.60.0
python-dotenv>=1.0.0

# Vertex AI (for RAG Engine)
google-cloud-aiplatform[reasoningengine,vertexai]>=1.60.0

# Utilities
python-dotenv>=1.0.0
requests>=2.31.0  # For downloading documents
```

### RAG Corpus Setup

Run the corpus setup script at startup to create and populate the knowledge base:

```bash
# First time setup
python memory/setup_corpus.py

# This will:
# 1. Create or get existing RAG corpus
# 2. Upload documents from data/knowledge_base/
# 3. Update .env with RAG_CORPUS value
```

**No vector database needed!** Vertex AI RAG Engine is a fully managed service.

---

## Testing Strategy

### Unit Tests

1. **Working Memory Tests**
   - Message addition and retrieval
   - Context formatting
   - Session management

2. **Episodic Memory Tests**
   - Reflection generation quality
   - Storage and retrieval accuracy
   - Similarity matching

3. **Semantic Memory Tests**
   - Document chunking quality
   - Retrieval relevance
   - Context injection

4. **Procedural Memory Tests**
   - Guideline updates
   - Rule synthesis quality
   - Persistence across sessions

### Integration Tests

1. **Full Conversation Flows**
   - Multi-turn conversations with memory
   - Session end and memory persistence
   - Cross-session memory recall

2. **Memory Interactions**
   - Working + Episodic integration
   - Working + Semantic integration
   - All systems working together

### User Acceptance Tests

1. **Memory Scenarios**
   - User preferences remembered across sessions
   - Past conversation context recalled appropriately
   - Knowledge base facts correctly retrieved
   - Behavioral improvements over time

---

## Success Metrics

1. **Working Memory**
   - ✓ Maintains context within session
   - ✓ Proper message history formatting
   - ✓ No context loss during conversation

2. **Episodic Memory**
   - ✓ Relevant past conversations retrieved (>80% relevance)
   - ✓ Reflections accurately capture learnings
   - ✓ Similar conversations matched correctly

3. **Semantic Memory**
   - ✓ Factual questions answered with grounded information
   - ✓ Retrieval latency <2 seconds
   - ✓ Retrieved chunks are relevant (>75% relevance)

4. **Procedural Memory**
   - ✓ Guidelines evolve meaningfully over time
   - ✓ Agent behavior improves with accumulated experience
   - ✓ Rules remain coherent and actionable

5. **Overall System**
   - ✓ Response time <5 seconds
   - ✓ User satisfaction with memory capabilities
   - ✓ Successful multi-session interactions

---

## Potential Challenges & Solutions

### Challenge 1: Context Window Limits
**Problem:** Too much memory context exceeds model limits

**Solutions:**
- Implement smart summarization of older memories
- Use relevance scoring to filter memories
- Compress episodic reflections over time
- Implement tiered memory (hot/warm/cold storage)

### Challenge 2: Memory Retrieval Quality
**Problem:** Retrieved memories not relevant or useful

**Solutions:**
- Fine-tune embedding models on domain data
- Implement hybrid search (semantic + keyword)
- Add metadata filtering (time, topic, importance)
- Use re-ranking models for better results

### Challenge 3: Computational Cost
**Problem:** Multiple vector DB queries slow down responses

**Solutions:**
- Implement caching for frequently accessed memories
- Batch memory operations where possible
- Use async/parallel retrieval
- Optimize vector DB indexing

### Challenge 4: Memory Consistency
**Problem:** Conflicting information across memory types

**Solutions:**
- Implement memory validation and deduplication
- Add timestamp-based precedence rules
- Use LLM to resolve conflicts
- Implement memory consolidation processes

### Challenge 5: Privacy & Data Management
**Problem:** Storing sensitive conversation data

**Solutions:**
- Implement PII detection and redaction
- Add user controls for memory deletion
- Anonymize stored conversations
- Follow data retention policies

---

## Future Enhancements (Development)

1. **Advanced Episodic Features**
   - Emotion tracking in conversations
   - User preference evolution tracking
   - Conversation importance scoring
   - Automatic memory consolidation and summarization

2. **Enhanced Semantic Memory**
   - Multi-modal knowledge (images, code, tables)
   - Real-time knowledge updates
   - Source attribution and citations
   - Confidence scoring for retrieved facts

3. **Procedural Memory Evolution**
   - Meta-learning (learning how to learn)
   - Automatic tool creation based on patterns
   - Strategy adaptation based on success metrics
   - A/B testing of behavioral rules

4. **Memory Optimization**
   - Hierarchical memory structures
   - Attention-based memory retrieval
   - Memory importance and forgetting curves (Ebbinghaus)
   - Cross-conversation memory linking
   - Caching for frequently accessed memories

---

## References

1. **Agentic Memory Notebook**
   - URL: https://github.com/ALucek/agentic-memory
   - Key concepts: 4 memory types, reflection generation, hybrid search

2. **CoALA Paper**
   - Cognitive Architectures for Language Agents
   - URL: https://arxiv.org/pdf/2309.02427
   - Theoretical foundation for memory systems

3. **Google ADK Documentation**
   - Getting Started: https://google.github.io/adk-docs/get-started/
   - API Reference: https://google.github.io/adk-docs/api/
   - Examples: https://github.com/google/adk-samples

4. **Related Research**
   - MemGPT: Hierarchical memory management
   - Voyager: Skill library as memory
   - TiM: Think-in-Memory approach
   - Retroformer: Policy gradient memory optimization
   - MemoryBank: Long-term memory with forgetting curves

---

## Getting Started (Development)

### Quick Start Commands

```bash
# 1. Set up environment
cd memory-agent
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# 2. Authenticate with Google Cloud (already done)
gcloud auth application-default login

# 3. Initialize RAG corpus (first time only)
python memory/setup_corpus.py
# This creates the Vertex AI RAG corpus and uploads documents

# 4. Run the agent
adk web

# 5. Access web interface
# Open browser to http://localhost:4200
```

**That's it!** No Docker, no vector database setup. Vertex AI RAG Engine is fully managed.

### Development Workflow

1. **Phase 1:** Foundation Setup - Install deps, create RAG corpus, upload docs
2. **Phase 2:** Working Memory - Use ADK's InMemoryMemoryService
3. **Phase 3:** Episodic Memory - JSON file for conversation reflections
4. **Phase 4:** Semantic Memory - Vertex AI RAG retrieval tool
5. **Phase 5:** Procedural Memory - Text file with behavioral rules
6. **Phase 6:** Integration - Combine all memories with ADK's native lifecycle
7. Test thoroughly at each phase and iterate

**Key Philosophy:**
- **Use ADK RAG pattern** - Follow proven sample for semantic memory
- **Let ADK handle conversation** - Working memory, message history, session state
- **Keep files simple** - JSON for episodic, text for procedural
- **Leverage managed services** - Vertex AI RAG handles all embedding and retrieval complexity

---

## Conclusion

This plan provides a development-focused roadmap for building an ADK agent with sophisticated memory capabilities inspired by cognitive architectures. By leveraging ADK's native features and Vertex AI managed services, the agent implements four memory types with minimal infrastructure:

- **Working Memory** - ADK's InMemoryMemoryService handles conversation context automatically
- **Episodic Memory** - Simple JSON file stores and retrieves past conversation reflections
- **Semantic Memory** - Vertex AI RAG Engine provides enterprise-grade knowledge retrieval
- **Procedural Memory** - Text file with evolving behavioral rules

**Key Design Principles:**
1. **Use ADK RAG Sample Pattern** - Follow proven ADK RAG implementation for semantic memory
2. **Leverage Managed Services** - Vertex AI RAG Engine handles embeddings and retrieval
3. **Keep Files Simple** - JSON for episodic, text for procedural (human-readable, easy to debug)
4. **ADK Native First** - Let ADK handle conversation flow, we enrich with memories
5. **Minimal Dependencies** - Just ADK and Vertex AI SDK (no vector databases to manage)

**Architecture Highlights:**
- **No custom vector DB needed** - Vertex AI RAG is fully managed
- **Corpus created at startup** - Automatic initialization following ADK RAG sample
- **File-based persistence** - Simple, readable, debuggable
- **Zero infrastructure** - No Docker, no databases, no configuration overhead

The phased approach ensures systematic development, with each memory type building on the previous ones. The final integrated system will provide a rich, contextual, and continuously improving agent experience.

**Next Steps:**
1. Review and approve this plan
2. Set up development environment (Phase 1)
   - Run `python memory/setup_corpus.py` to create RAG corpus
3. Implement memory types one at a time (Phases 2-5)
4. Integrate with ADK's native lifecycle (Phase 6)
5. Test and iterate

---

*Document Version: 3.0 (ADK RAG + File-Based Memories)*
*Created: 2025-11-13*
*Last Updated: 2025-11-13*
*Based on: https://github.com/google/adk-samples/tree/main/python/agents/RAG*
