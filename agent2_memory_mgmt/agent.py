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
from .memory.memory_system import MemorySystem
from dotenv import load_dotenv

load_dotenv()

# Initialize the unified memory system
memory_system = MemorySystem()

# Get all tools from memory system
tools = memory_system.get_all_tools()

# Build instruction with all memory context
# Note: This will be enhanced to be dynamic per-query in future iterations
instruction = memory_system.build_dynamic_instruction()

# Create the root agent
root_agent = Agent(
    model='gemini-2.5-flash',
    name='agent2_memory_mgmt',
    description='An intelligent agent that loves interacting with the customer like a regular LLM. However it also has some tools to help with working, episodic, semantic, and procedural memory',
    instruction=instruction,
    tools=tools,
)

# Print memory system status
print(memory_system.get_memory_status())
print("\n✓ Memory Agent Ready")
print("  Run 'adk web' to start interacting\n")
