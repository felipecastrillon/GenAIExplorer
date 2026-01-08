# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""
Unified Memory System: Integrates all four types of memory.

- Working Memory: ADK's InMemoryMemoryService (session state)
- Episodic Memory: Past conversation reflections (JSON file)
- Semantic Memory: Knowledge retrieval (Vertex AI RAG)
- Procedural Memory: Behavioral guidelines (text file)
"""

import os
from typing import Optional
from dotenv import load_dotenv

from .episodic_memory import (
    retrieve_episodic_memory,
    format_episodic_memories,
    init_episodic_memory,
)
from .procedural_memory import load_procedural_memory
from .semantic_memory import create_rag_retrieval_tool

load_dotenv()


class MemorySystem:
    """
    Unified memory system that integrates all four memory types.

    This class provides a single interface for accessing and managing
    all memory components of the agent.
    """

    def __init__(self):
        """Initialize the memory system."""
        # Initialize episodic memory file
        init_episodic_memory()

        # Create RAG tool for semantic memory
        self.rag_tool = create_rag_retrieval_tool()

        # Load procedural memory
        self.procedural_rules = load_procedural_memory()

        # Configuration
        self.episodic_retrieval_limit = int(os.getenv("EPISODIC_RETRIEVAL_LIMIT", "3"))

        print("\n" + "=" * 70)
        print("Memory System Initialized")
        print("=" * 70)
        print("✓ Working Memory: ADK InMemoryMemoryService (built-in)")
        print("✓ Episodic Memory: JSON file storage")
        if self.rag_tool:
            print("✓ Semantic Memory: Vertex AI RAG Engine")
        else:
            print("⚠ Semantic Memory: Disabled (run setup_corpus.py)")
        print("✓ Procedural Memory: Text file guidelines")
        print("=" * 70 + "\n")

    def build_dynamic_instruction(self, user_query: Optional[str] = None) -> str:
        """
        Build agent instruction enriched with memories.

        Args:
            user_query: Optional user query to retrieve relevant episodic memories

        Returns:
            Complete instruction string with memory context
        """
        # Base instruction
        base = """You are a helpful AI assistant with advanced memory capabilities.

You have access to four types of memory:
- **Working Memory**: Session state (managed by ADK)
- **Episodic Memory**: Past conversation experiences
- **Semantic Memory**: Knowledge base retrieval
- **Procedural Memory**: Behavioral guidelines"""

        # Add procedural rules
        procedural_section = ""
        if self.procedural_rules:
            procedural_section = f"""

**Behavioral Guidelines (Procedural Memory):**
{self.procedural_rules}"""

        # Add episodic context if query provided
        episodic_section = ""
        if user_query:
            relevant_memories = retrieve_episodic_memory(
                user_query,
                limit=self.episodic_retrieval_limit
            )
            if relevant_memories:
                formatted_memories = format_episodic_memories(relevant_memories)
                episodic_section = f"""

**Relevant Past Experiences (Episodic Memory):**
{formatted_memories}

Use these past experiences to inform your current response."""

        # Semantic memory instructions
        semantic_section = """

**Using Semantic Memory (Knowledge Base):**
When users ask questions about cognitive architectures, agent memory systems, or
related research topics, USE the retrieve_knowledge tool to get accurate, grounded
information from the knowledge base. This provides factual answers backed by research
papers and technical documentation. Always prefer using this tool over relying on
general knowledge when the topic relates to agent memory or cognitive architectures."""

        # Working memory instructions
        working_section = """

**Using Working Memory:**
Use the memory tools (remember_user_info, recall_user_info, etc.) to store
and retrieve user information during the current session."""

        # Episodic memory usage instructions
        episodic_usage_section = """

**When User Asks About Past Conversations or Memories:**
When the user asks questions like "what did we discuss before?", "what are my past conversations?",
"show me my memories", or similar requests about historical interactions, you should:
1. Access the episodic memories that have been loaded (shown below in your context)
2. Summarize the key points from those past conversation reflections
3. Highlight what was discussed, what worked well, and important learnings
4. Present this in a clear, concise manner to help the user recall past interactions"""

        # Combine all sections
        instruction = (
            base +
            procedural_section +
            episodic_section +
            semantic_section +
            working_section +
            episodic_usage_section
        )

        print("-----INSTRUCTION" + str(instruction))

        return instruction

    def get_all_tools(self):
        """
        Get all memory-related tools.

        Returns:
            List of tool functions
        """
        from ..tools.memory_tools import (
            remember_user_info,
            recall_user_info,
            save_conversation_reflection,
            get_memory_summary,
        )

        tools = [
            remember_user_info,
            recall_user_info,
            save_conversation_reflection,
            get_memory_summary,
        ]

        # Add RAG tool if configured
        if self.rag_tool:
            tools.append(self.rag_tool)

        # Note: Google Search tool cannot be mixed with other tools in Gemini
        # If you need Google Search, create a separate agent with only search tools

        return tools

    def get_memory_status(self) -> dict:
        """
        Get status of all memory systems.

        Returns:
            Dictionary with memory system status
        """
        from .episodic_memory import get_all_reflections
        from .procedural_memory import get_procedural_summary

        return {
            "working_memory": "ADK InMemoryMemoryService (active)",
            "episodic_memory": {
                "enabled": True,
                "reflection_count": len(get_all_reflections()),
                "retrieval_limit": self.episodic_retrieval_limit,
            },
            "semantic_memory": {
                "enabled": self.rag_tool is not None,
                "corpus": os.getenv("RAG_CORPUS", "Not configured"),
            },
            "procedural_memory": get_procedural_summary(),
        }
