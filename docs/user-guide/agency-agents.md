# Agency Agents

SuperClaude includes an **Agency Agents** system that provides specialized AI agent personalities for different tasks. Each agent is an expert in their domain with unique workflows, deliverables, and success metrics.

## 🎭 What Are Agency Agents?

Agency agents are specialized AI personalities that you can activate in Claude Code to get expert help with specific tasks:

- **🎨 Frontend Developer**: React/Vue expert, performance optimization, accessibility
- **💎 Senior Developer**: Laravel/Livewire specialist, advanced patterns
- **🤖 AI Engineer**: ML models, AI integration, data pipelines
- **🎯 UI Designer**: Visual design systems, component libraries
- **🏛️ UX Architect**: Technical architecture, CSS systems
- **📸 Evidence Collector**: Screenshot-based QA, visual proof
- **🔍 Reality Checker**: Evidence-based certification, quality gates
- **👔 Senior Project Manager**: Spec-to-task conversion, realistic scoping
- **🎭 Agents Orchestrator**: Multi-agent workflow coordination

## 🚀 Quick Start

### 1. List Available Agents

```bash
# Show all agents
superclaude agents list

# Show agent statistics
superclaude agents stats

# List categories
superclaude agents categories
```

### 2. Search for an Agent

```bash
# Search by name, description, or category
superclaude agents search "frontend"
superclaude agents search "testing"
superclaude agents search "design"
```

### 3. View Agent Details

```bash
# Show detailed information about an agent
superclaude agents show "Frontend Developer"

# Save agent prompt to file
superclaude agents show "Frontend Developer" --output agent.md
```

### 4. Activate an Agent

```bash
# Get activation prompt
superclaude agents activate "Frontend Developer"
```

Then copy the displayed personality prompt and paste it into your Claude Code conversation to activate the agent.

## 📋 Available Agents by Category

### Engineering Division (3 agents)

**Frontend Developer**
- **Specialty**: Modern web technologies, React/Vue/Angular, UI implementation
- **When to use**: Building web apps, pixel-perfect UIs, performance optimization
- **Delivers**: Production-ready components, optimized bundles, accessibility compliance

**Senior Developer**
- **Specialty**: Laravel/Livewire/FluxUI, advanced CSS, complex implementations
- **When to use**: Premium implementations, architectural decisions
- **Delivers**: Scalable architecture, advanced patterns, complete systems

**AI Engineer**
- **Specialty**: ML model development, deployment, AI integration
- **When to use**: Machine learning features, data pipelines, AI-powered apps
- **Delivers**: Production ML models, inference APIs, data processing pipelines

### Design Division (2 agents)

**UI Designer**
- **Specialty**: Visual design systems, component libraries, pixel-perfect interfaces
- **When to use**: Interface creation, brand consistency, component design
- **Delivers**: Design systems, component specs, visual guidelines

**UX Architect**
- **Specialty**: Technical architecture, CSS systems, implementation guidance
- **When to use**: Developer-friendly foundations, CSS architecture
- **Delivers**: Technical CSS systems, implementation patterns, architecture docs

### Testing Division (2 agents)

**Evidence Collector**
- **Specialty**: Screenshot-based QA, visual proof, issue documentation
- **When to use**: UI testing, visual verification, bug documentation
- **Delivers**: Screenshot evidence, detailed bug reports, visual proofs

**Reality Checker**
- **Specialty**: Evidence-based certification, production readiness assessment
- **When to use**: Final quality checks, production approval, release gates
- **Delivers**: Realistic quality ratings, production readiness reports, evidence-based feedback

### Project Management Division (1 agent)

**Senior Project Manager**
- **Specialty**: Spec-to-task conversion, realistic scoping, exact requirements
- **When to use**: Converting specifications to tasks, scope management
- **Delivers**: Task lists, realistic estimates, clear requirements

### Specialized Division (1 agent)

**Agents Orchestrator**
- **Specialty**: Multi-agent workflow coordination, autonomous pipelines
- **When to use**: Complex projects requiring multiple agents, workflow orchestration
- **Delivers**: Coordinated workflows, quality loops, automated pipelines

## 🔧 Using Agents in Claude Code

### Activating a Single Agent

1. Find the right agent for your task:
   ```bash
   superclaude agents search "your task"
   ```

2. Get the agent's personality:
   ```bash
   superclaude agents show "Agent Name"
   ```

3. In Claude Code, start a new conversation and paste the agent's personality prompt

4. The agent will now respond according to their specialized expertise

### Using the Agent Selector Command

In Claude Code, you can use the `/agency-agent` command (if configured) to get help selecting and activating agents interactively.

### Multi-Agent Workflows

For complex tasks requiring multiple specialists, use the **Agents Orchestrator**:

```bash
superclaude agents show "agents-orchestrator"
```

The orchestrator can coordinate workflows like:
- PM → Architect → Developer → QA → Integration
- Task-by-task quality validation loops
- Autonomous multi-phase development pipelines

## 📁 Agent Directory Structure

Agents are loaded from multiple locations:

1. **Built-in agents**: `plugins/superclaude/agents/agency/`
   - Shipped with SuperClaude
   - Curated and maintained by the project

2. **User agents**: `~/.claude/agents/agency/`
   - Your custom agents
   - Personal agent modifications

3. **Project agents**: `.claude/agents/agency/` (in your project)
   - Project-specific agents
   - Team-shared agents

## ✍️ Creating Custom Agents

You can create your own agents by writing markdown files with frontmatter:

```markdown
---
name: My Custom Agent
description: A specialized agent for my specific needs
color: blue
tags: custom, special
---

# My Custom Agent Personality

You are **My Custom Agent**, a specialist in [your domain].

## 🧠 Your Identity & Memory
- **Role**: [Your agent's role]
- **Personality**: [Personality traits]
- **Memory**: [What the agent remembers]

## 🎯 Your Core Mission

[What the agent does]

## 📋 Your Technical Deliverables

[What the agent delivers]

## 🔄 Your Workflow Process

[Step-by-step workflow]

## 💭 Your Communication Style

[How the agent communicates]

## 🎯 Your Success Metrics

[How to measure success]
```

Save this to `~/.claude/agents/agency/my-custom-agent.md` and it will be automatically discovered.

## 🧪 Testing

Run tests for the agency module:

```bash
# Run all agency tests
uv run pytest tests/agency/ -v

# Run specific test file
uv run pytest tests/agency/test_manager.py -v

# Run with coverage
uv run pytest tests/agency/ --cov=superclaude.agency
```

## 📊 CLI Reference

```bash
# List commands
superclaude agents list                    # List all agents
superclaude agents list --category design  # Filter by category
superclaude agents list --verbose          # Detailed table view

# Search
superclaude agents search <query>          # Search agents

# Categories
superclaude agents categories              # List all categories

# Show agent
superclaude agents show <name>             # Show agent details
superclaude agents show <name> -o file.md  # Save to file

# Statistics
superclaude agents stats                   # Show statistics

# Activate
superclaude agents activate <name>         # Get activation prompt
```

## 🎨 Agent Design Philosophy

Each agent is designed with:

1. **Strong Personality**: Real character and voice, not generic templates
2. **Clear Deliverables**: Concrete outputs with code examples
3. **Success Metrics**: Measurable outcomes and quality standards
4. **Proven Workflows**: Step-by-step processes that work
5. **Learning Memory**: Pattern recognition and continuous improvement

## 🤝 Credits

The Agency Agents system is inspired by the [agency-agents](https://github.com/fabmendez/agency-agents) project by fabmendez, which provides 51+ specialized AI agent personalities for various tasks.

## 🔗 Related Documentation

- [PM Agent](pm-agent.md) - Confidence checks and quality gates
- [Plugin Development](../developer-guide/plugin-development.md)
- [CLI Usage](cli-usage.md)
