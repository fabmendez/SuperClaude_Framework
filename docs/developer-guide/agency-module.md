# Agency Module Developer Guide

The `superclaude.agency` module provides infrastructure for managing specialized AI agent personalities.

## Architecture

### Module Structure

```
src/superclaude/agency/
├── __init__.py       # Public API exports
├── agent.py          # Agent and AgentMetadata data models
├── parser.py         # Markdown file parser with frontmatter
├── loader.py         # Directory-based agent loading
└── manager.py        # Agent search, filter, and activation
```

### Data Flow

```
Agent Files (.md)
    ↓
AgentParser (parse frontmatter + content)
    ↓
AgentLoader (scan directories)
    ↓
AgentManager (search, filter, activate)
    ↓
CLI / Plugin Commands
```

## Core Components

### Agent Model

```python
from superclaude.agency import Agent, AgentMetadata

# AgentMetadata holds frontmatter data
metadata = AgentMetadata(
    name="Frontend Developer",
    description="Expert in React and Vue",
    color="cyan",
    category="engineering",
    tags=["react", "vue", "frontend"],
    specialty="Modern web development",
    when_to_use="Building web applications"
)

# Agent combines metadata with content
agent = Agent(
    metadata=metadata,
    content="# Frontend Developer\n...",
    file_path=Path("engineering/frontend-dev.md")
)

# Access properties
print(agent.name)            # "Frontend Developer"
print(agent.description)     # "Expert in React and Vue"
print(agent.category)        # "engineering"
print(agent.get_prompt())    # Full personality text
```

### AgentParser

Parses markdown files with YAML-like frontmatter:

```python
from superclaude.agency import AgentParser
from pathlib import Path

# Parse a file
agent = AgentParser.parse_file(Path("agent.md"))

# Parse content directly
content = """---
name: Test Agent
description: A test agent
color: blue
---

# Test Agent Personality
"""

agent = AgentParser.parse_content(content, Path("test.md"))
```

**Frontmatter Format**:
- Required: `name`, `description`
- Optional: `color`, `tags`
- Category extracted from file path

### AgentLoader

Loads agents from directories:

```python
from superclaude.agency import AgentLoader
from pathlib import Path

loader = AgentLoader()

# Load from single directory
agents = loader.load_from_directory(Path("agents/"), recursive=True)

# Load from multiple directories
agents = loader.load_from_multiple_directories([
    Path("plugins/superclaude/agents/agency/"),
    Path.home() / ".claude/agents/agency/"
])

# Get default directories (built-in + user + project)
directories = loader.get_default_directories()

# Load all from defaults
agents = loader.load_all_agents()
```

**Directory Priority**:
1. Built-in: `plugins/superclaude/agents/agency/`
2. User: `~/.claude/agents/agency/`
3. Project: `.claude/agents/agency/`

### AgentManager

High-level management API:

```python
from superclaude.agency import AgentManager

manager = AgentManager()

# Search agents
results = manager.search("frontend")     # Search by name/description/category
results = manager.search("react")        # Search in tags too

# Get by name
agent = manager.get_by_name("Frontend Developer")

# Get by category
engineering_agents = manager.get_by_category("engineering")

# List categories
categories = manager.get_categories()    # ['engineering', 'design', ...]

# Get statistics
stats = manager.get_stats()
# {
#   'total_agents': 9,
#   'categories': {'engineering': 3, 'design': 2, ...},
#   'category_count': 5,
#   'directories_searched': 1
# }

# Format for display
output = manager.format_agent_list()
print(output)

# Activate agent
prompt = manager.activate_agent(agent)

# Reload (if agents were added/modified)
manager.reload()
```

## Creating Agents

### Agent File Format

```markdown
---
name: Agent Name
description: Brief description of what the agent does
color: cyan  # Optional visual identifier
tags: tag1, tag2, tag3  # Optional tags for search
---

# Agent Name Personality

You are **Agent Name**, [description of role].

## 🧠 Your Identity & Memory
- **Role**: [Primary role]
- **Personality**: [Personality traits]
- **Memory**: [What the agent remembers]
- **Experience**: [Background and expertise]

## 🎯 Your Core Mission

### Primary Responsibilities
- Responsibility 1
- Responsibility 2
- Responsibility 3

## 🚨 Critical Rules You Must Follow

### Rule Category 1
- Rule 1
- Rule 2

### Rule Category 2
- Rule 3
- Rule 4

## 📋 Your Technical Deliverables

### Deliverable Type 1
\`\`\`language
// Code example
\`\`\`

### Deliverable Type 2
\`\`\`language
// Code example
\`\`\`

## 🔄 Your Workflow Process

### Step 1: [Step Name]
- Action 1
- Action 2

### Step 2: [Step Name]
- Action 1
- Action 2

## 📋 Your Deliverable Template

\`\`\`markdown
# Template for deliverables
...
\`\`\`

## 💭 Your Communication Style

- **Be specific**: "Example of specific communication"
- **Focus on**: [Communication focus]
- **Think about**: [Thinking patterns]

## 🔄 Learning & Memory

Remember and build expertise in:
- **Pattern 1**: [Description]
- **Pattern 2**: [Description]

## 🎯 Your Success Metrics

You're successful when:
- Metric 1 is achieved
- Metric 2 is achieved
- Metric 3 is achieved

## 🚀 Advanced Capabilities

### Advanced Feature 1
- Description

### Advanced Feature 2
- Description
```

### Agent Categories

Organize agents by category using subdirectories:

```
agents/agency/
├── engineering/
│   ├── frontend-developer.md
│   ├── backend-architect.md
│   └── senior-developer.md
├── design/
│   ├── ui-designer.md
│   └── ux-architect.md
├── testing/
│   ├── evidence-collector.md
│   └── reality-checker.md
├── product/
│   └── product-manager.md
└── specialized/
    └── agents-orchestrator.md
```

The parent directory name becomes the category.

## Testing

### Test Structure

```
tests/agency/
├── __init__.py
├── test_parser.py     # AgentParser tests
├── test_loader.py     # AgentLoader tests
└── test_manager.py    # AgentManager tests
```

### Writing Tests

```python
import pytest
from pathlib import Path
from superclaude.agency import AgentManager, AgentLoader, AgentParser

def test_parse_agent(tmp_path):
    """Test parsing an agent file."""
    agent_file = tmp_path / "test-agent.md"
    agent_file.write_text("""---
name: Test Agent
description: A test
---

# Test Agent
""")

    agent = AgentParser.parse_file(agent_file)
    assert agent.name == "Test Agent"

def test_load_agents(tmp_path):
    """Test loading agents from directory."""
    # Create test agents
    (tmp_path / "category").mkdir()
    (tmp_path / "category" / "agent.md").write_text("""---
name: Test
description: Test agent
---

# Test
""")

    loader = AgentLoader()
    agents = loader.load_from_directory(tmp_path)
    assert len(agents) == 1

def test_search_agents(monkeypatch):
    """Test searching agents."""
    # Mock loader to return test agents
    manager = AgentManager()
    results = manager.search("frontend")
    assert len(results) > 0
```

### Running Tests

```bash
# Run all agency tests
uv run pytest tests/agency/ -v

# Run specific test file
uv run pytest tests/agency/test_manager.py -v

# Run with coverage
uv run pytest tests/agency/ --cov=superclaude.agency --cov-report=html

# Run specific test
uv run pytest tests/agency/test_parser.py::test_parse_valid_agent_file -v
```

## CLI Integration

The agency module integrates with the SuperClaude CLI:

```python
# src/superclaude/cli/agents.py
import click
from superclaude.agency import AgentManager

@click.group()
def agents():
    """Manage agency agents."""
    pass

@agents.command()
def list():
    """List all agents."""
    manager = AgentManager()
    output = manager.format_agent_list()
    click.echo(output)
```

Register with main CLI:

```python
# src/superclaude/cli/main.py
from .agents import agents

main.add_command(agents)
```

## Plugin Integration

Create a Claude Code command for agent selection:

```markdown
<!-- plugins/superclaude/commands/agency-agent.md -->
---
name: "Agency Agent Selector"
description: "Browse and activate agents"
---

# Agency Agent Selector

Help users find and activate the right agent for their task.

## Workflow

1. Understand user's need
2. Search for relevant agents:
   ```bash
   uv run superclaude agents search "query"
   ```
3. Present options
4. Activate selected agent:
   ```bash
   uv run superclaude agents show "Agent Name"
   ```
5. Present full personality prompt to Claude
```

## API Reference

### Agent

```python
@dataclass
class Agent:
    metadata: AgentMetadata
    content: str
    file_path: Path

    @property
    def name(self) -> str: ...
    @property
    def description(self) -> str: ...
    @property
    def category(self) -> Optional[str]: ...
    @property
    def color(self) -> Optional[str]: ...

    def get_prompt(self) -> str: ...
    def to_dict(self) -> dict: ...
```

### AgentMetadata

```python
@dataclass
class AgentMetadata:
    name: str
    description: str
    color: Optional[str] = None
    category: Optional[str] = None
    tags: list[str] = field(default_factory=list)
    specialty: Optional[str] = None
    when_to_use: Optional[str] = None
```

### AgentParser

```python
class AgentParser:
    @classmethod
    def parse_file(cls, file_path: Path) -> Optional[Agent]: ...

    @classmethod
    def parse_content(cls, content: str, file_path: Path) -> Optional[Agent]: ...
```

### AgentLoader

```python
class AgentLoader:
    def load_from_directory(
        self,
        directory: Path,
        recursive: bool = True
    ) -> List[Agent]: ...

    def load_from_multiple_directories(
        self,
        directories: List[Path]
    ) -> List[Agent]: ...

    def get_default_directories(self) -> List[Path]: ...
    def load_all_agents(self) -> List[Agent]: ...
```

### AgentManager

```python
class AgentManager:
    @property
    def agents(self) -> List[Agent]: ...

    def reload(self) -> List[Agent]: ...
    def search(self, query: str) -> List[Agent]: ...
    def get_by_name(self, name: str) -> Optional[Agent]: ...
    def get_by_category(self, category: str) -> List[Agent]: ...
    def get_categories(self) -> List[str]: ...
    def get_stats(self) -> Dict[str, any]: ...
    def format_agent_list(self, agents: Optional[List[Agent]] = None) -> str: ...
    def activate_agent(self, agent: Agent) -> str: ...
```

## Best Practices

### 1. Agent Design

- **Strong personality**: Give agents unique voice and style
- **Clear deliverables**: Specify concrete outputs with examples
- **Success metrics**: Define measurable outcomes
- **Workflows**: Provide step-by-step processes

### 2. File Organization

- Use category subdirectories
- Name files with kebab-case: `frontend-developer.md`
- Include README in each category (will be skipped by loader)

### 3. Frontmatter

- Always include `name` and `description`
- Use `color` for visual identification
- Add `tags` for better searchability
- Keep descriptions concise (one line)

### 4. Testing

- Test agent parsing with valid and invalid frontmatter
- Test directory loading with various structures
- Test search with different query types
- Mock dependencies in integration tests

### 5. Performance

- Agents are loaded lazily (on first access)
- Use `reload()` only when agents are added/modified
- Cache agent list in manager for repeated access

## Troubleshooting

### Agent Not Found

- Check frontmatter syntax (YAML-like format)
- Ensure `name` and `description` are present
- Verify file is in a searched directory
- Run `superclaude agents stats` to see what's loaded

### Category Not Detected

- Category comes from parent directory name
- Agents in root are 'uncategorized'
- Use subdirectories: `category/agent.md`

### Parsing Errors

- Check frontmatter delimiters: `---`
- Ensure frontmatter is at file start
- Validate key:value format
- Remove unsupported YAML syntax (use simple key:value)

## Future Enhancements

- [ ] YAML parser for complex frontmatter
- [ ] Agent versioning and updates
- [ ] Agent marketplace/registry
- [ ] Agent composition (combining agents)
- [ ] Agent templates for common patterns
- [ ] Interactive agent builder CLI
- [ ] Agent performance metrics
- [ ] Integration with PM Agent patterns
