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
Episodic Memory: Storage and retrieval of past conversation reflections.

Stores reflections in a JSON file for persistence across sessions.
Uses simple keyword matching for retrieval.
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional
from dotenv import load_dotenv

load_dotenv()

EPISODIC_MEMORY_FILE = os.getenv("EPISODIC_MEMORY_FILE", "data/episodic_memory.json")


def init_episodic_memory():
    """Initialize episodic memory file if it doesn't exist."""
    if not os.path.exists(EPISODIC_MEMORY_FILE):
        os.makedirs(os.path.dirname(EPISODIC_MEMORY_FILE), exist_ok=True)
        with open(EPISODIC_MEMORY_FILE, 'w') as f:
            json.dump({"reflections": []}, f, indent=2)
        print(f"✓ Initialized episodic memory file: {EPISODIC_MEMORY_FILE}")


def store_episodic_memory(reflection: dict):
    """
    Store conversation reflection in JSON file.

    Args:
        reflection: Dictionary containing:
            - conversation: Full conversation text
            - context_tags: List of 2-4 keywords
            - conversation_summary: One-sentence summary
            - what_worked: Effective strategies used
            - what_to_avoid: Pitfalls to avoid
    """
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

    print(f"✓ Stored episodic memory: {reflection_entry['id']}")
    print(f"  Summary: {reflection.get('conversation_summary', 'N/A')}")


def retrieve_episodic_memory(query: str, limit: int = 3) -> List[Dict]:
    """
    Retrieve relevant past conversations using keyword matching.

    Args:
        query: Query string to match against
        limit: Maximum number of reflections to return

    Returns:
        List of relevant reflection dictionaries, sorted by relevance score
    """
    init_episodic_memory()

    # Load reflections
    with open(EPISODIC_MEMORY_FILE, 'r') as f:
        data = json.load(f)

    reflections = data.get("reflections", [])

    if not reflections:
        return []

    # Simple keyword matching on context_tags and summary
    query_lower = query.lower()
    scored_reflections = []

    for reflection in reflections:
        score = 0
        # Check context_tags
        for tag in reflection.get("context_tags", []):
            if tag.lower() in query_lower or query_lower in tag.lower():
                score += 2

        # Check summary
        summary = reflection.get("conversation_summary", "").lower()
        if query_lower in summary or any(word in summary for word in query_lower.split()):
            score += 1

        # Check conversation text for partial matches
        conversation = reflection.get("conversation", "").lower()
        query_words = query_lower.split()
        matching_words = sum(1 for word in query_words if word in conversation)
        if matching_words > 0:
            score += matching_words * 0.5

        if score > 0:
            scored_reflections.append((score, reflection))

    # Sort by score and return top matches
    scored_reflections.sort(reverse=True, key=lambda x: x[0])
    return [ref for score, ref in scored_reflections[:limit]]


def get_all_reflections() -> List[Dict]:
    """
    Get all episodic memory reflections.

    Returns:
        List of all reflection dictionaries
    """
    init_episodic_memory()

    with open(EPISODIC_MEMORY_FILE, 'r') as f:
        data = json.load(f)

    return data.get("reflections", [])


def format_episodic_memories(memories: List[Dict]) -> str:
    """
    Format episodic memories for inclusion in system prompt.

    Args:
        memories: List of reflection dictionaries

    Returns:
        Formatted string for prompt injection
    """
    if not memories:
        return ""

    formatted_parts = []
    for i, memory in enumerate(memories, 1):
        part = f"""
Past Experience #{i}:
Summary: {memory.get('conversation_summary', 'N/A')}
What worked: {memory.get('what_worked', 'N/A')}
What to avoid: {memory.get('what_to_avoid', 'N/A')}
Tags: {', '.join(memory.get('context_tags', []))}
"""
        formatted_parts.append(part.strip())

    return "\n\n".join(formatted_parts)


def generate_reflection(conversation_text: str, llm_function) -> dict:
    """
    Generate reflection from conversation text using LLM.

    Args:
        conversation_text: Full conversation as string
        llm_function: Function to call LLM for reflection generation

    Returns:
        Dictionary with reflection fields
    """
    reflection_prompt = f"""
You are analyzing a conversation to create a memory reflection that will help guide future interactions.

Review the conversation and create a memory reflection following these rules:
1. For any field where you don't have enough information, use "N/A"
2. Be concise - each string should be one clear sentence
3. Focus on information that would be useful for similar future conversations
4. Context_tags should be 2-4 specific keywords

Output valid JSON in exactly this format:
{{
    "context_tags": ["keyword1", "keyword2", "keyword3"],
    "conversation_summary": "One sentence describing what the conversation accomplished",
    "what_worked": "Most effective approach or strategy used",
    "what_to_avoid": "Most important pitfall or ineffective approach to avoid"
}}

Conversation to analyze:
{conversation_text}

Return only the JSON, no additional text.
"""

    # This will be implemented when we have the LLM available
    # For now, return a template
    return {
        "conversation": conversation_text,
        "context_tags": ["general", "interaction"],
        "conversation_summary": "User interaction",
        "what_worked": "Responded to user queries",
        "what_to_avoid": "N/A"
    }
