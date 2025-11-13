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
Procedural Memory: Behavioral guidelines that evolve over time.

Stores rules in a simple text file that can be manually edited
or updated by LLM based on episodic learnings.
"""

import os
from typing import Set
from dotenv import load_dotenv

load_dotenv()

PROCEDURAL_MEMORY_FILE = os.getenv("PROCEDURAL_MEMORY_FILE", "config/procedural_memory.txt")


def load_procedural_memory() -> str:
    """
    Load behavioral guidelines from procedural memory file.

    Returns:
        Contents of procedural memory file as string
    """
    if not os.path.exists(PROCEDURAL_MEMORY_FILE):
        print(f"⚠ Warning: Procedural memory file not found: {PROCEDURAL_MEMORY_FILE}")
        return ""

    with open(PROCEDURAL_MEMORY_FILE, 'r') as f:
        return f.read()


def save_procedural_memory(content: str):
    """
    Save behavioral guidelines to procedural memory file.

    Args:
        content: Guidelines text to save
    """
    os.makedirs(os.path.dirname(PROCEDURAL_MEMORY_FILE), exist_ok=True)

    with open(PROCEDURAL_MEMORY_FILE, 'w') as f:
        f.write(content)

    print(f"✓ Updated procedural memory: {PROCEDURAL_MEMORY_FILE}")


def update_procedural_memory(
    what_worked: Set[str],
    what_to_avoid: Set[str],
    llm_function=None
) -> str:
    """
    Update procedural memory based on episodic learnings.

    Args:
        what_worked: Set of strategies that worked well
        what_to_avoid: Set of approaches to avoid
        llm_function: Optional LLM function to generate refined guidelines

    Returns:
        Updated procedural memory content
    """
    current_guidelines = load_procedural_memory()

    if not llm_function:
        # Simple update: append new learnings
        new_content = current_guidelines + "\n\n# Updated from recent experiences:\n"

        if what_worked:
            new_content += "\n## What worked well:\n"
            for item in what_worked:
                if item and item != "N/A":
                    new_content += f"- {item}\n"

        if what_to_avoid:
            new_content += "\n## What to avoid:\n"
            for item in what_to_avoid:
                if item and item != "N/A":
                    new_content += f"- {item}\n"

        save_procedural_memory(new_content)
        return new_content

    # Use LLM to synthesize refined guidelines
    update_prompt = f"""
You are maintaining a continuously updated list of the most important procedural behavior instructions for an AI assistant.

CURRENT GUIDELINES:
{current_guidelines}

NEW LEARNINGS:
What Worked Well:
{chr(10).join(f"- {item}" for item in what_worked if item and item != "N/A")}

What To Avoid:
{chr(10).join(f"- {item}" for item in what_to_avoid if item and item != "N/A")}

Please generate an updated list of up to 10 key behavioral guidelines that:
1. Preserves the most valuable insights from current guidelines
2. Incorporates new learnings from recent feedback
3. Synthesizes insights where multiple learnings relate

Requirements:
- Each guideline should be specific and actionable
- Focus on distinct aspects of behavior
- Include clear rationale when helpful
- Order by importance/impact
- Cover diverse interaction aspects

Format each as:
[#]. [Instruction/Guideline]

Return only the updated guidelines list, no preamble or explanation.
"""

    # Call LLM to generate refined guidelines
    updated_guidelines = llm_function(update_prompt)

    save_procedural_memory(updated_guidelines)
    return updated_guidelines


def get_procedural_summary() -> dict:
    """
    Get summary information about procedural memory.

    Returns:
        Dictionary with procedural memory stats
    """
    content = load_procedural_memory()
    lines = [line.strip() for line in content.split('\n') if line.strip()]

    # Count guidelines (lines starting with numbers or bullets)
    guidelines = [line for line in lines if line[0].isdigit() or line.startswith('-')]

    return {
        "total_lines": len(lines),
        "guideline_count": len(guidelines),
        "file_path": PROCEDURAL_MEMORY_FILE,
        "file_exists": os.path.exists(PROCEDURAL_MEMORY_FILE)
    }
