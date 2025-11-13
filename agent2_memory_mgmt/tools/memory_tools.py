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
