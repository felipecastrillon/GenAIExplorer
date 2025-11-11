# Google Agent Development Kit (ADK) - AI Agent Development Guide

A comprehensive guide for AI agents to effectively use ADK resources when coding applications.

## 🤖 Guide for AI Agents

This document is designed to help AI agents efficiently access, navigate, and utilize Google ADK resources when building applications.

### When to Use This Guide
- When asked to build an ADK agent or application
- When troubleshooting ADK-specific issues
- When looking for ADK code examples or patterns
- When needing to understand ADK concepts or APIs

### How to Use Resources Efficiently

**Primary Tools:**
1. **WebFetch**: Access documentation pages and extract information
   - Use for: Official docs, tutorials, README files
   - Prompt examples: "Extract all code examples", "Get installation steps"

2. **GitHub CLI (`gh`)**: Access repositories without cloning
   - `gh repo view REPO` - View README and overview
   - `gh api repos/OWNER/REPO/contents/PATH` - List or read files
   - `gh search code --repo REPO "PATTERN"` - Search for code patterns
   - **Prefer this over cloning** for quick file access

3. **Bash Tool (git clone)**: Only when extensive file access is needed
   - Use sparingly - most tasks don't require full clones
   - Only clone when you need to run code or access many files

4. **Read Tool**: Examine local files after cloning
   - Use after `git clone` to read specific files
   - Combine with `Glob` to find files by pattern

### Resource Priority Guide

When building an ADK application, access resources in this order:

1. **ADK Samples** (#6) - Find similar use case examples
2. **Main Documentation Hub** (#4) - Get API details and concepts
3. **Getting Started Guide** (#9) - Setup and installation
4. **Official Tutorials** (#7) - Learn specific features
5. **ADK Python Repo** (#1) - Deep dive into implementation
6. **Google Cloud Docs** (#5) - Deployment and cloud integration

## GitHub Repositories

### 1. ADK Python
- **URL**: https://github.com/google/adk-python
- **Description**: Open-source, code-first Python toolkit for building, evaluating, and deploying sophisticated AI agents with flexibility and control

**🤖 When to Access:**
- When you need to understand the core ADK Python API structure
- When looking for code examples and implementation patterns
- When checking available modules and their usage
- When investigating bugs or implementation details

**🤖 How to Access:**
```bash
# View repository overview and README
gh repo view google/adk-python

# View specific file (e.g., README)
gh repo view google/adk-python --web README.md

# Search for code patterns
gh search code --repo google/adk-python "pattern here"

# Only clone if you need extensive file access
git clone https://github.com/google/adk-python.git
```

**🤖 Navigation Guide:**
- `src/` - Core ADK Python source code
- `examples/` - Quick code examples and demos
- `README.md` - Installation and quick start instructions
- `pyproject.toml` - Dependencies and package configuration

**🤖 Extracting Code Examples:**
1. Use `gh search code --repo google/adk-python "def agent"` to find agent definitions
2. Use `gh api repos/google/adk-python/contents/examples` to list examples
3. Use `gh api repos/google/adk-python/contents/examples/filename.py` to read specific files
4. Use `WebFetch` on raw GitHub URLs: `https://raw.githubusercontent.com/google/adk-python/main/examples/file.py`

---

### 2. ADK Documentation Repository
- **URL**: https://github.com/google/adk-docs
- **Description**: Documentation repository for the Agent Development Kit

**🤖 When to Access:**
- When you need raw documentation source files
- When looking for detailed concept explanations
- When the main docs site is not providing enough detail

**🤖 How to Access:**
```bash
# View repository overview
gh repo view google/adk-docs

# Search documentation content
gh search code --repo google/adk-docs "topic here"

# Only clone if you need extensive access
git clone https://github.com/google/adk-docs.git
```

**🤖 Navigation Guide:**
- `docs/` - Main documentation content (usually in Markdown)
- `tutorials/` - Tutorial content files
- `api/` - API reference documentation

**🤖 Extracting Code Examples:**
1. Use `gh search code --repo google/adk-docs "```python"` to find Python code blocks
2. Use `gh api repos/google/adk-docs/contents/docs` to browse documentation structure
3. Use `WebFetch` on raw URLs for specific docs files

---

### 3. ADK Web
- **URL**: https://github.com/google/adk-web
- **Description**: Built-in developer UI integrated with Agent Development Kit for easier agent development and debugging

**🤖 When to Access:**
- When implementing the ADK Web UI for development
- When understanding how to integrate debugging interfaces
- When customizing the developer experience

**🤖 How to Access:**
```bash
# View repository overview
gh repo view google/adk-web

# Search for integration patterns
gh search code --repo google/adk-web "integration pattern"

# Clone only if building custom UI
git clone https://github.com/google/adk-web.git
```

**🤖 Navigation Guide:**
- `src/` - Web UI source code
- `examples/` - Integration examples
- `README.md` - Setup and usage instructions

**🤖 Extracting Code Examples:**
1. Use `gh repo view google/adk-web` for README and quick start
2. Use `gh api repos/google/adk-web/contents/examples` to list examples
3. Use `WebFetch` on raw GitHub URLs for specific files

## Official Documentation

### 4. Main Documentation Hub
- **URL**: https://google.github.io/adk-docs/
- **Description**: The primary resource with comprehensive guides and API references

**🤖 When to Access:**
- When you need comprehensive API documentation
- When looking for concept explanations and architecture guides
- When searching for best practices and design patterns
- **PRIORITY**: This should be your FIRST stop for any ADK question

**🤖 How to Access:**
```bash
# Use WebFetch to access any documentation page
# Example: Get started guide
WebFetch(url="https://google.github.io/adk-docs/get-started/",
         prompt="Extract installation steps and code examples")

# Example: API reference
WebFetch(url="https://google.github.io/adk-docs/api/",
         prompt="Find information about agents and tools")
```

**🤖 Navigation Guide:**
- `/get-started/` - Installation and quick start
- `/tutorials/` - Step-by-step tutorials
- `/concepts/` - Core concepts and architecture
- `/api/` - API reference documentation
- `/guides/` - How-to guides for specific tasks
- `/examples/` - Code examples and patterns

**🤖 Extracting Code Examples:**
1. Use `WebFetch` with prompts like "Extract all Python code examples"
2. Look for installation commands, import statements, and basic patterns
3. Navigate to `/tutorials/` for complete working examples
4. Check `/examples/` for real-world patterns

---

### 5. Google Cloud Documentation
- **Quickstart**: https://cloud.google.com/vertex-ai/generative-ai/docs/agent-development-kit/quickstart
- **Overview**: https://cloud.google.com/agent-builder/docs/agent-development-kit/overview
- **Description**: Official Google Cloud integration guides

**🤖 When to Access:**
- When deploying to Google Cloud / Vertex AI
- When setting up cloud authentication
- When integrating with Vertex AI Agent Engine Runtime
- When using Google Cloud-specific features

**🤖 How to Access:**
```bash
# Use WebFetch for Google Cloud docs
WebFetch(url="https://cloud.google.com/vertex-ai/generative-ai/docs/agent-development-kit/quickstart",
         prompt="Extract quickstart steps and deployment instructions")
```

**🤖 Navigation Guide:**
- **Quickstart**: Setup and first deployment
- **Overview**: Architecture and integration points
- **Authentication**: Service account and API setup
- **Deployment**: How to deploy agents to production

**🤖 Extracting Code Examples:**
1. Focus on authentication and deployment code
2. Look for `gcloud` CLI commands
3. Extract cloud-specific configuration examples
4. Get Vertex AI integration patterns

## Hands-On Tutorials

### 6. ADK Samples
- **URL**: https://github.com/google/adk-samples
- **Description**: A collection of sample agents built with Agent Development Kit (ADK)
- **Python Examples**: academic-research, blog-writer, customer-service, data-science, financial-advisor, RAG, and many more

**🤖 When to Access:**
- **PRIORITY**: When building a new ADK application (START HERE for code templates)
- When looking for complete, working examples
- When you need to understand specific use cases (RAG, customer service, etc.)
- When searching for implementation patterns for specific features

**🤖 How to Access:**
```bash
# List all available samples
gh api repos/google/adk-samples/contents

# View a specific sample
gh repo view google/adk-samples

# Search for specific patterns across samples
gh search code --repo google/adk-samples "agent definition"

# Clone if you need to run or modify extensively
git clone https://github.com/google/adk-samples.git
```

**🤖 Navigation Guide:**
- Each directory is a complete, runnable example
- `academic-research/` - Research assistant agent
- `blog-writer/` - Content generation agent
- `customer-service/` - Customer support agent
- `data-science/` - Data analysis agent
- `financial-advisor/` - Financial advice agent
- `RAG/` - Retrieval-augmented generation examples

**🤖 Extracting Code Examples:**
1. **BEST APPROACH**: Browse samples directory to find relevant use case
2. Use `gh api repos/google/adk-samples/contents/SAMPLE_NAME` to explore structure
3. Read specific files: `gh api repos/google/adk-samples/contents/SAMPLE_NAME/main.py`
4. Or use `WebFetch` on raw URLs: `https://raw.githubusercontent.com/google/adk-samples/main/SAMPLE_NAME/main.py`
5. Each sample typically has: `main.py`, `requirements.txt`, `README.md`

**🤖 Usage Pattern:**
```
1. Identify the closest sample to your use case
2. Read the sample's README.md for overview
3. Examine main.py for agent structure
4. Check requirements.txt for dependencies
5. Adapt the pattern to your specific needs
```

---

### 7. Official ADK Tutorials
- **URL**: https://google.github.io/adk-docs/tutorials/
- **Description**: Step-by-step progressive tutorials introducing different ADK features

**🤖 When to Access:**
- When learning a specific ADK feature step-by-step
- When you need progressive examples (beginner → advanced)
- When understanding how features work together

**🤖 How to Access:**
```bash
# Use WebFetch to access tutorials
WebFetch(url="https://google.github.io/adk-docs/tutorials/",
         prompt="List all available tutorials and extract code from [specific tutorial]")
```

**🤖 Navigation Guide:**
- Tutorials are typically ordered by complexity
- Each tutorial builds on previous concepts
- Look for tutorial names matching your current task

**🤖 Extracting Code Examples:**
1. Use `WebFetch` to access specific tutorial pages
2. Extract code blocks sequentially (they build on each other)
3. Pay attention to explanatory text between code blocks
4. Follow the progression from simple to complex

---

### 8. Google Codelabs
- **URL**: https://codelabs.developers.google.com/devsite/codelabs/build-agents-with-adk-foundation
- **Description**: Interactive codelab for building AI agents with ADK foundations

**🤖 When to Access:**
- When you need a structured, hands-on introduction
- When looking for foundational concepts with interactive elements
- When the user specifically mentions wanting a tutorial

**🤖 How to Access:**
```bash
# Use WebFetch to extract codelab content
WebFetch(url="https://codelabs.developers.google.com/devsite/codelabs/build-agents-with-adk-foundation",
         prompt="Extract all code examples and step-by-step instructions")
```

**🤖 Extracting Code Examples:**
1. Codelabs present code in sequential steps
2. Extract code blocks in order
3. Note the explanations and context for each step
4. Look for "What you'll learn" and "What you'll build" sections

## Quick Starts

### 9. Getting Started Guide
- **URL**: https://google.github.io/adk-docs/get-started/
- **Description**: Get your first Python agent running in under 20 minutes

**🤖 When to Access:**
- **PRIORITY**: When starting a new ADK project from scratch
- When setting up the development environment
- When looking for installation instructions
- When you need the minimal code to get started

**🤖 How to Access:**
```bash
# Use WebFetch to get quick start information
WebFetch(url="https://google.github.io/adk-docs/get-started/",
         prompt="Extract installation commands, setup steps, and the minimal working example")
```

**🤖 Extracting Code Examples:**
1. Look for installation commands (pip install, etc.)
2. Extract the minimal "Hello World" agent example
3. Get configuration and setup instructions
4. Note any environment variables or API keys needed

---

## Curated Resources

### 10. Community Resource Collection
- **URL**: https://medium.com/google-cloud/a-curated-list-of-resources-for-googles-agent-development-kit-adk-159a5449624f
- **Description**: Curated list including quickstarts, articles, and community resources

**🤖 When to Access:**
- When official docs don't have enough examples
- When looking for community-contributed patterns
- When searching for blog posts and articles
- When you need alternative explanations or approaches

**🤖 How to Access:**
```bash
# Use WebFetch to access the Medium article
WebFetch(url="https://medium.com/google-cloud/a-curated-list-of-resources-for-googles-agent-development-kit-adk-159a5449624f",
         prompt="Extract all resource links and categorize them")
```

**🤖 Extracting Information:**
1. Get links to additional tutorials and articles
2. Find community projects and examples
3. Discover alternative learning resources
4. Look for real-world use cases and case studies

---

## 🤖 AI Agent Workflow for Building ADK Applications

### Phase 1: Understand Requirements
1. Clarify what type of agent is needed (RAG, customer service, data analysis, etc.)
2. Identify key features and integrations required

### Phase 2: Find Relevant Examples
1. **START HERE**: Check ADK Samples (#6) for similar use cases
   ```bash
   gh api repos/google/adk-samples/contents
   ```
2. If found, use `WebFetch` or `gh api` to read the sample code
3. Use the sample as a template for your implementation

### Phase 3: Consult Documentation
1. Access Main Documentation Hub (#4) for API details
   ```bash
   WebFetch(url="https://google.github.io/adk-docs/api/",
            prompt="Find documentation for [specific feature]")
   ```
2. Check tutorials (#7) for step-by-step guidance on specific features
3. Review Getting Started Guide (#9) for setup if starting from scratch

### Phase 4: Implementation
1. Use code from samples as starting point
2. Adapt patterns to specific requirements
3. Reference API docs for detailed method signatures and options
4. Check Google Cloud docs (#5) for deployment-specific configurations

### Phase 5: Troubleshooting
1. Search ADK Python repository (#1) for similar issues or implementations
   ```bash
   gh search code --repo google/adk-python "error message or pattern"
   ```
2. Check documentation for best practices and common pitfalls
3. Review sample code for proper usage patterns

---

## 🤖 Quick Reference Command Cheat Sheet

```bash
# View repository README and overview
gh repo view google/adk-samples

# List repository contents
gh api repos/google/adk-samples/contents
gh api repos/google/adk-samples/contents/SUBDIRECTORY

# Search for code patterns
gh search code --repo google/adk-python "pattern here"
gh search code --repo google/adk-samples "agent definition"

# Read specific file (returns base64, need to decode)
gh api repos/google/adk-samples/contents/path/to/file.py

# Access documentation
WebFetch(url="https://google.github.io/adk-docs/SECTION/",
         prompt="Extract relevant information")

# Access raw files directly
WebFetch(url="https://raw.githubusercontent.com/google/adk-samples/main/path/to/file.py",
         prompt="Extract the complete code")

# Only clone when necessary (extensive file access needed)
git clone https://github.com/google/adk-samples.git
```

---

## About ADK

Google's Agent Development Kit (ADK) is a flexible and modular framework for developing and deploying AI agents. It is optimized for Gemini and the Google ecosystem, but is model-agnostic, deployment-agnostic, and built for compatibility with other frameworks.

### Key Features
- **Code-first approach**: Define agents in Python with full control
- **Modular architecture**: Compose agents from reusable components
- **Model-agnostic**: Works with Gemini, OpenAI, and other LLMs
- **Deployment-agnostic**: Deploy locally, to cloud, or serverless
- **Built-in tooling**: Includes ADK Web UI for development and debugging
