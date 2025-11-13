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
Semantic Memory: Vertex AI RAG Engine for knowledge retrieval.
Based on: https://github.com/google/adk-samples/tree/main/python/agents/RAG
"""

import os
from google.adk.tools.retrieval.vertex_ai_rag_retrieval import VertexAiRagRetrieval
from vertexai.preview import rag
from dotenv import load_dotenv

load_dotenv()


def create_rag_retrieval_tool():
    """
    Create Vertex AI RAG retrieval tool for semantic memory.

    Returns:
        VertexAiRagRetrieval tool or None if RAG_CORPUS not configured
    """
    rag_corpus = os.environ.get("RAG_CORPUS")

    if not rag_corpus or rag_corpus.strip() == "":
        print("⚠ Warning: RAG_CORPUS not set in .env file.")
        print("  Semantic memory (knowledge retrieval) will be disabled.")
        print("  Run 'python memory/setup_corpus.py' to set up the knowledge base.")
        return None

    # Get configuration from environment
    top_k = int(os.getenv("SEMANTIC_TOP_K", "10"))
    distance_threshold = float(os.getenv("SEMANTIC_DISTANCE_THRESHOLD", "0.6"))

    retrieve_knowledge = VertexAiRagRetrieval(
        name='retrieve_knowledge',
        description=(
            'Use this tool ONLY when the user asks questions specifically about agent memory, '
            'memory systems, cognitive architectures, or memory types (episodic, semantic, '
            'procedural, working memory). Do NOT use for general questions, casual conversation, '
            'or topics unrelated to agent memory systems.'
        ),
        rag_resources=[
            rag.RagResource(rag_corpus=rag_corpus)
        ],
        similarity_top_k=top_k,
        vector_distance_threshold=distance_threshold,
    )

    print(f"✓ Semantic memory (RAG) initialized")
    print(f"  Corpus: {rag_corpus}")
    print(f"  Top K: {top_k}")
    print(f"  Distance threshold: {distance_threshold}")

    return retrieve_knowledge
