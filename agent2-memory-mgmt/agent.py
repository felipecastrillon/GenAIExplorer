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
Memory Agent with Four Types of Memory:
- Working Memory: ADK's InMemoryMemoryService (session state)
- Episodic Memory: Past conversation reflections (JSON file)
- Semantic Memory: Knowledge retrieval (Vertex AI RAG)
- Procedural Memory: Behavioral guidelines (text file)

This agent integrates all four memory types following cognitive architecture principles.
"""

from google.adk import Agent
from google.adk.agents.callback_context import CallbackContext
from .memory.memory_system import MemorySystem
from .memory.episodic_memory import get_all_reflections, format_episodic_memories
from dotenv import load_dotenv

load_dotenv()

# Initialize the unified memory system
memory_system = MemorySystem()

# Get all tools from memory system
tools = memory_system.get_all_tools()


def load_episodic_memories_on_startup(callback_context: CallbackContext):
    """
    Before agent callback to load recent episodic memories into context.

    This loads the most recent episodic memory reflections and makes them
    available to the agent at startup.
    """
    # Get all episodic memories
    all_memories = get_all_reflections()

    if all_memories:
        # Get the most recent memories (limit from config)
        limit = memory_system.episodic_retrieval_limit
        recent_memories = sorted(
            all_memories,
            key=lambda x: x.get('timestamp', ''),
            reverse=True
        )[:limit]

        if recent_memories:
            formatted_memories = format_episodic_memories(recent_memories)

            # Store in callback context state so it's available to agent
            callback_context.state['_episodic_memories'] = formatted_memories

            print(f"✓ Loaded {len(recent_memories)} recent episodic memories")
    else:
        callback_context.state['_episodic_memories'] = ""
        print("ℹ No episodic memories found")


# Build base instruction with memory context
# The episodic memories will be dynamically loaded via callback
base_instruction = memory_system.build_dynamic_instruction()

# Enhanced instruction that includes episodic memories from callback state
instruction = base_instruction + """

{_episodic_memories}
"""

# Create the root agent
root_agent = Agent(
    model='gemini-2.5-flash',
    name='agent2_memory_mgmt',
    description='An intelligent agent that loves interacting with the customer like a regular LLM. However it also has some tools to help with working, episodic, semantic, and procedural memory',
    instruction=instruction,
    tools=tools,
    before_agent_callback=load_episodic_memories_on_startup,
)

# Print memory system status
print(memory_system.get_memory_status())
print("\n✓ Memory Agent Ready")
print("  Run 'adk web' to start interacting\n")
