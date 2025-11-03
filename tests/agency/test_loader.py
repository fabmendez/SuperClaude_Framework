"""Tests for agency agent loader."""

import pytest
from pathlib import Path
from superclaude.agency.loader import AgentLoader


@pytest.fixture
def sample_agents_dir(tmp_path):
    """Create a temporary directory with sample agents."""
    # Create category directories
    (tmp_path / "engineering").mkdir()
    (tmp_path / "design").mkdir()

    # Create agent files
    agents = [
        {
            "path": tmp_path / "engineering" / "frontend-dev.md",
            "content": """---
name: Frontend Developer
description: Frontend expert
color: cyan
---

# Frontend Developer
You are a frontend developer.
""",
        },
        {
            "path": tmp_path / "engineering" / "backend-dev.md",
            "content": """---
name: Backend Developer
description: Backend expert
color: green
---

# Backend Developer
You are a backend developer.
""",
        },
        {
            "path": tmp_path / "design" / "ui-designer.md",
            "content": """---
name: UI Designer
description: Design expert
color: purple
---

# UI Designer
You are a UI designer.
""",
        },
    ]

    for agent in agents:
        agent["path"].write_text(agent["content"])

    # Add a README that should be skipped
    (tmp_path / "README.md").write_text("# README")

    return tmp_path


def test_load_from_directory(sample_agents_dir):
    """Test loading agents from directory."""
    loader = AgentLoader()
    agents = loader.load_from_directory(sample_agents_dir)

    assert len(agents) == 3
    agent_names = {agent.name for agent in agents}
    assert "Frontend Developer" in agent_names
    assert "Backend Developer" in agent_names
    assert "UI Designer" in agent_names


def test_load_skips_readme(sample_agents_dir):
    """Test that README files are skipped."""
    loader = AgentLoader()
    agents = loader.load_from_directory(sample_agents_dir)

    # Should not include README
    for agent in agents:
        assert "README" not in agent.name


def test_load_from_empty_directory(tmp_path):
    """Test loading from empty directory."""
    loader = AgentLoader()
    agents = loader.load_from_directory(tmp_path)

    assert len(agents) == 0


def test_load_from_nonexistent_directory(tmp_path):
    """Test loading from non-existent directory."""
    loader = AgentLoader()
    agents = loader.load_from_directory(tmp_path / "nonexistent")

    assert len(agents) == 0


def test_load_non_recursive(tmp_path):
    """Test non-recursive loading."""
    # Create nested structure
    (tmp_path / "subdir").mkdir()

    root_agent = tmp_path / "root-agent.md"
    root_agent.write_text("""---
name: Root Agent
description: Root level
---

# Root Agent
""")

    nested_agent = tmp_path / "subdir" / "nested-agent.md"
    nested_agent.write_text("""---
name: Nested Agent
description: Nested level
---

# Nested Agent
""")

    loader = AgentLoader()
    agents = loader.load_from_directory(tmp_path, recursive=False)

    assert len(agents) == 1
    assert agents[0].name == "Root Agent"


def test_load_from_multiple_directories(tmp_path):
    """Test loading from multiple directories."""
    # Create first directory
    first_dir = tmp_path / "first"
    first_dir.mkdir()

    first_agent = first_dir / "first-agent.md"
    first_agent.write_text("""---
name: First Agent
description: From first directory
---

# First Agent
""")

    # Create second directory
    second_dir = tmp_path / "second"
    second_dir.mkdir()

    second_agent = second_dir / "second-agent.md"
    second_agent.write_text("""---
name: Second Agent
description: From second directory
---

# Second Agent
""")

    loader = AgentLoader()
    agents = loader.load_from_multiple_directories([first_dir, second_dir])

    assert len(agents) == 2  # 1 from first_dir + 1 from second_dir
    agent_names = {agent.name for agent in agents}
    assert "First Agent" in agent_names
    assert "Second Agent" in agent_names


def test_get_default_directories():
    """Test getting default directories."""
    loader = AgentLoader()
    directories = loader.get_default_directories()

    # Should return a list of Path objects
    assert isinstance(directories, list)
    assert all(isinstance(d, Path) for d in directories)
