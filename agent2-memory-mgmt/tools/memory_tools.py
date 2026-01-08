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
Working Memory Tools: Tools that use ADK's tool_context.state for session storage.

These tools demonstrate Phase 2: Working Memory using ADK's InMemoryMemoryService.
The tool_context.state dictionary is automatically managed by ADK and persists
within the current session.
"""


def remember_user_info(info_type: str, value: str, tool_context) -> str:
    """
    Remember user information in working memory (current session).

    Args:
        info_type: Type of information (e.g., 'name', 'favorite_food', 'location')
        value: The value to remember
        tool_context: ADK's tool context (automatically provided)

    Returns:
        Confirmation message
    """
    # Get existing user_info or create new dict
    user_info = tool_context.state.get('user_info', {})

    # Update the information
    user_info[info_type] = value

    # Reassign to state to ensure ADK detects the change
    tool_context.state['user_info'] = user_info

    print(f"....tool context state is {tool_context.state}")
    print(f"..........I'll remember that your {info_type} is {value}")

    return f"I'll remember that your {info_type} is {value}"


def recall_user_info(info_type: str, tool_context) -> str:
    """
    Recall user information from working memory (current session).

    Args:
        info_type: Type of information to recall
        tool_context: ADK's tool context (automatically provided)

    Returns:
        The stored information or a message if not found
    """
    # Get user_info from session state
    user_info = tool_context.state.get('user_info', {})

    if info_type in user_info:
        return f"Your {info_type} is {user_info[info_type]}"
    else:
        return f"I don't have information about your {info_type} in this session"


def list_remembered_info(tool_context) -> str:
    """
    List all information remembered in the current session.

    Args:
        tool_context: ADK's tool context (automatically provided)

    Returns:
        List of all remembered information
    """
    user_info = tool_context.state.get('user_info', {})

    if not user_info:
        return "I haven't remembered any information about you in this session yet"

    items = [f"- {key}: {value}" for key, value in user_info.items()]
    return "Here's what I remember about you in this session:\n" + "\n".join(items)


def remember_preference(preference_type: str, value: str, tool_context) -> str:
    """
    Remember user preferences in working memory.

    Args:
        preference_type: Type of preference (e.g., 'communication_style', 'topics_of_interest')
        value: The preference value
        tool_context: ADK's tool context (automatically provided)

    Returns:
        Confirmation message
    """
    # Get existing preferences or create new dict
    preferences = tool_context.state.get('preferences', {})

    # Update the preference
    preferences[preference_type] = value

    # Reassign to state to ensure ADK detects the change
    tool_context.state['preferences'] = preferences

    return f"I've noted your preference: {preference_type} = {value}"


def get_session_summary(tool_context) -> str:
    """
    Get a summary of everything stored in working memory for this session.

    Args:
        tool_context: ADK's tool context (automatically provided)

    Returns:
        Summary of session state
    """
    user_info = tool_context.state.get('user_info', {})
    preferences = tool_context.state.get('preferences', {})

    summary_parts = []

    if user_info:
        summary_parts.append("User Information:")
        for key, value in user_info.items():
            summary_parts.append(f"  - {key}: {value}")

    if preferences:
        summary_parts.append("\nUser Preferences:")
        for key, value in preferences.items():
            summary_parts.append(f"  - {key}: {value}")

    if not summary_parts:
        return "No information stored in working memory for this session"

    return "\n".join(summary_parts)


def save_conversation_reflection(tool_context) -> str:
    """
    Save the current conversation to episodic memory.

    Use this tool when the user explicitly asks to:
    - "save this information"
    - "reflect and save"
    - "save this reflection"
    - "remember this conversation"
    - "save this to memory"

    This will capture all conversation messages since the last reflection save
    (or from the beginning of the session) and create a memory reflection
    for future retrieval.

    Args:
        tool_context: ADK's tool context (automatically provided)

    Returns:
        Confirmation message
    """
    from ..memory.episodic_memory import generate_reflection, store_episodic_memory

    try:
        # Get the last reflection save timestamp from state
        last_save_timestamp = tool_context.state.get('last_reflection_timestamp', 0)

        # Access the conversation events from the session
        # tool_context inherits from CallbackContext which has session property
        session = tool_context.session
        events = session.events

        # Filter events since last reflection save
        recent_events = [e for e in events if e.timestamp > last_save_timestamp]

        if not recent_events:
            return "No new conversation to save. The conversation hasn't progressed since the last reflection."

        # Build conversation text from events
        conversation_parts = []
        for event in recent_events:
            # Get the author (user or agent name)
            author = event.author

            # Extract text content from the event
            if event.content and event.content.parts:
                for part in event.content.parts:
                    if hasattr(part, 'text') and part.text:
                        conversation_parts.append(f"{author}: {part.text}")

        if not conversation_parts:
            return "No text content found in recent conversation to save."

        conversation_text = "\n".join(conversation_parts)

        # Generate reflection using Vertex AI LLM
        reflection = generate_reflection(conversation_text)

        # Store in episodic memory
        store_episodic_memory(reflection)

        # Update the last save timestamp
        tool_context.state['last_reflection_timestamp'] = events[-1].timestamp if events else 0

        return f"✓ Conversation reflection saved to episodic memory!\n\nSaved {len(recent_events)} conversation turns. This reflection will be available in future sessions to help inform similar conversations."

    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print(f"Error saving reflection: {error_details}")
        return f"Failed to save reflection: {str(e)}"


def get_memory_summary(tool_context) -> str:
    """
    Get a comprehensive summary of all episodic memories using Gemini.

    Use this tool when the user asks to:
    - "show me my memories"
    - "summarize my memories"
    - "what do you remember about me"
    - "recall my memories"

    Args:
        tool_context: ADK's tool context (automatically provided)

    Returns:
        Comprehensive summary generated by Gemini
    """
    from ..memory.episodic_memory import summarize_all_memories
    return summarize_all_memories()
