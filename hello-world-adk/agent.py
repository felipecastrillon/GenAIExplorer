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

"""Hello World ADK Agent - A simple example agent."""

import os
from dotenv import load_dotenv
from google.adk import Agent

# Load environment variables from .env file
load_dotenv()


def greet(name: str) -> str:
    """Greet someone by name.

    Args:
        name: The name of the person to greet.

    Returns:
        A friendly greeting message.
    """
    return f"Hello, {name}! Welcome to the Google Agent Development Kit!"


def get_current_time() -> str:
    """Get the current time.

    Returns:
        A string with the current time.
    """
    from datetime import datetime
    return f"The current time is {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"


# Define the root agent
root_agent = Agent(
    model='gemini-2.5-flash',
    name='hello_world_agent',
    description='A simple Hello World agent that can greet people and tell the time.',
    instruction="""
    You are a friendly Hello World agent.
    You can greet people by name using the greet tool.
    You can tell people the current time using the get_current_time tool.
    Be polite and friendly in your responses.
    When someone asks you to greet them or says hello, use the greet tool with their name if provided.
    When someone asks for the time, use the get_current_time tool.
    """,
    tools=[
        greet,
        get_current_time,
    ],
)
