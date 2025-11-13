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
Setup script for Vertex AI RAG corpus.
Creates or retrieves a corpus and uploads documents from data/knowledge_base/.
Based on: https://github.com/google/adk-samples/tree/main/python/agents/RAG
"""

from google.auth import default
from google.api_core.exceptions import ResourceExhausted
import vertexai
from vertexai.preview import rag
import os
from dotenv import load_dotenv, set_key
import glob

# Load environment variables from .env file in parent directory
env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
load_dotenv(dotenv_path=env_path)

# Configuration
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
if not PROJECT_ID:
    raise ValueError(
        "GOOGLE_CLOUD_PROJECT environment variable not set. Please set it in your .env file."
    )

LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")
if not LOCATION:
    raise ValueError(
        "GOOGLE_CLOUD_LOCATION environment variable not set. Please set it in your .env file."
    )

CORPUS_DISPLAY_NAME = "agent2_memory_mgmt_knowledge_base"
CORPUS_DESCRIPTION = "Knowledge base for agent2_memory_mgmt with episodic, semantic, and procedural memory"
KNOWLEDGE_BASE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "knowledge_base")
ENV_FILE_PATH = env_path


def initialize_vertex_ai():
    """Initialize Vertex AI with project credentials."""
    credentials, _ = default()
    vertexai.init(
        project=PROJECT_ID, location=LOCATION, credentials=credentials
    )
    print(f"Initialized Vertex AI for project: {PROJECT_ID}, location: {LOCATION}")


def create_or_get_corpus():
    """Creates a new corpus or retrieves an existing one."""
    embedding_model_config = rag.EmbeddingModelConfig(
        publisher_model="publishers/google/models/text-embedding-004"
    )

    # Check for existing corpus
    existing_corpora = rag.list_corpora()
    corpus = None
    for existing_corpus in existing_corpora:
        if existing_corpus.display_name == CORPUS_DISPLAY_NAME:
            corpus = existing_corpus
            print(f"✓ Found existing corpus: '{CORPUS_DISPLAY_NAME}'")
            print(f"  Resource name: {corpus.name}")
            break

    if corpus is None:
        # Create new corpus
        corpus = rag.create_corpus(
            display_name=CORPUS_DISPLAY_NAME,
            description=CORPUS_DESCRIPTION,
            embedding_model_config=embedding_model_config,
        )
        print(f"✓ Created new corpus: '{CORPUS_DISPLAY_NAME}'")
        print(f"  Resource name: {corpus.name}")

    return corpus


def upload_file_to_corpus(corpus_name, file_path, display_name):
    """Uploads a file to the specified corpus."""
    print(f"  Uploading {display_name}...")
    try:
        rag_file = rag.upload_file(
            corpus_name=corpus_name,
            path=file_path,
            display_name=display_name,
            description=f"Knowledge document: {display_name}",
        )
        print(f"  ✓ Successfully uploaded {display_name}")
        return rag_file
    except ResourceExhausted as e:
        print(f"  ✗ Error uploading {display_name}: {e}")
        print("\n⚠ This error suggests you have exceeded the API quota for the embedding model.")
        print("  This is common for new Google Cloud projects.")
        print("  Please see the RAG sample README for quota increase instructions:")
        print("  https://github.com/google/adk-samples/tree/main/python/agents/RAG#troubleshooting")
        return None
    except Exception as e:
        print(f"  ✗ Error uploading {display_name}: {e}")
        return None


def update_env_file(corpus_name, env_file_path):
    """Updates the .env file with the corpus name."""
    try:
        set_key(env_file_path, "RAG_CORPUS", corpus_name)
        print(f"\n✓ Updated RAG_CORPUS in {env_file_path}")
        print(f"  Value: {corpus_name}")
    except Exception as e:
        print(f"✗ Error updating .env file: {e}")


def list_corpus_files(corpus_name):
    """Lists files in the specified corpus."""
    files = list(rag.list_files(corpus_name=corpus_name))
    print(f"\n📚 Total files in corpus: {len(files)}")
    for file in files:
        print(f"  - {file.display_name}")


def upload_documents_from_directory(corpus_name, directory):
    """Upload all supported documents from a directory."""
    if not os.path.exists(directory):
        print(f"\n⚠ Knowledge base directory not found: {directory}")
        print(f"  Creating directory...")
        os.makedirs(directory, exist_ok=True)
        print(f"  ✓ Created {directory}")
        print(f"\n💡 Add your knowledge documents (PDF, TXT, etc.) to {directory}")
        print(f"   Then run this script again to upload them.")
        return

    # Find all files (PDF, TXT, etc.)
    supported_extensions = ['*.pdf', '*.txt', '*.md', '*.html', '*.docx']
    files_to_upload = []

    for ext in supported_extensions:
        pattern = os.path.join(directory, ext)
        files_to_upload.extend(glob.glob(pattern))

    if not files_to_upload:
        print(f"\n⚠ No documents found in {directory}")
        print(f"  Supported formats: {', '.join(supported_extensions)}")
        print(f"\n💡 Add your knowledge documents to {directory}")
        print(f"   Then run this script again to upload them.")
        return

    print(f"\n📄 Found {len(files_to_upload)} document(s) to upload:")
    for file_path in files_to_upload:
        display_name = os.path.basename(file_path)
        upload_file_to_corpus(corpus_name, file_path, display_name)


def main():
    """Main function to set up the RAG corpus."""
    print("=" * 70)
    print("Memory Agent - RAG Corpus Setup")
    print("=" * 70)
    print()

    # Initialize Vertex AI
    initialize_vertex_ai()
    print()

    # Create or get corpus
    corpus = create_or_get_corpus()
    print()

    # Update .env file
    update_env_file(corpus.name, ENV_FILE_PATH)

    # Upload documents from knowledge_base directory
    upload_documents_from_directory(corpus.name, KNOWLEDGE_BASE_DIR)

    # List all files in corpus
    list_corpus_files(corpus.name)

    print()
    print("=" * 70)
    print("✓ Corpus setup complete!")
    print("=" * 70)
    print()
    print("Next steps:")
    print("  1. Run 'adk web' to start the agent")
    print("  2. Ask questions about your knowledge base")
    print()


if __name__ == "__main__":
    main()
