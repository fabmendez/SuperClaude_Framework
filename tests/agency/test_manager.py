"""Tests for agency agent manager."""

import pytest
from pathlib import Path
from superclaude.agency.manager import AgentManager
from superclaude.agency.agent import Agent, AgentMetadata


@pytest.fixture
def mock_agents(tmp_path, monkeypatch):
    """Create mock agents for testing."""
    # Create sample agents directory
    agents_dir = tmp_path / "agents"
    (agents_dir / "engineering").mkdir(parents=True)
    (agents_dir / "design").mkdir()

    agents = [
        {
            "path": agents_dir / "engineering" / "frontend.md",
            "content": """---
name: Frontend Developer
description: React and Vue expert
color: cyan
tags: react, vue, frontend
---

# Frontend Developer
""",
        },
        {
            "path": agents_dir / "engineering" / "backend.md",
            "content": """---
name: Backend Architect
description: API and database design
color: green
tags: api, database, backend
---

# Backend Architect
""",
        },
        {
            "path": agents_dir / "design" / "ui.md",
            "content": """---
name: UI Designer
description: Visual design systems
color: purple
tags: design, ui, visual
---

# UI Designer
""",
        },
    ]

    for agent in agents:
        agent["path"].write_text(agent["content"])

    # Monkeypatch the loader to use our test directory
    from superclaude.agency.loader import AgentLoader

    original_get_default = AgentLoader.get_default_directories

    def mock_get_default(self):
        return [agents_dir]

    monkeypatch.setattr(AgentLoader, "get_default_directories", mock_get_default)

    return agents_dir


def test_manager_loads_agents(mock_agents):
    """Test that manager loads agents."""
    manager = AgentManager()
    agents = manager.agents

    assert len(agents) == 3


def test_search_by_name(mock_agents):
    """Test searching agents by name."""
    manager = AgentManager()
    results = manager.search("Frontend")

    assert len(results) == 1
    assert results[0].name == "Frontend Developer"


def test_search_by_description(mock_agents):
    """Test searching agents by description."""
    manager = AgentManager()
    results = manager.search("API")

    assert len(results) == 1
    assert results[0].name == "Backend Architect"


def test_search_by_category(mock_agents):
    """Test searching agents by category."""
    manager = AgentManager()
    results = manager.search("engineering")

    assert len(results) == 2


def test_search_case_insensitive(mock_agents):
    """Test that search is case-insensitive."""
    manager = AgentManager()
    results = manager.search("FRONTEND")

    assert len(results) == 1


def test_search_no_results(mock_agents):
    """Test search with no matches."""
    manager = AgentManager()
    results = manager.search("nonexistent")

    assert len(results) == 0


def test_get_by_name(mock_agents):
    """Test getting agent by exact name."""
    manager = AgentManager()
    agent = manager.get_by_name("Frontend Developer")

    assert agent is not None
    assert agent.name == "Frontend Developer"


def test_get_by_name_case_insensitive(mock_agents):
    """Test getting agent by name is case-insensitive."""
    manager = AgentManager()
    agent = manager.get_by_name("frontend developer")

    assert agent is not None
    assert agent.name == "Frontend Developer"


def test_get_by_name_not_found(mock_agents):
    """Test getting non-existent agent."""
    manager = AgentManager()
    agent = manager.get_by_name("Nonexistent Agent")

    assert agent is None


def test_get_by_category(mock_agents):
    """Test getting agents by category."""
    manager = AgentManager()
    agents = manager.get_by_category("engineering")

    assert len(agents) == 2
    agent_names = {agent.name for agent in agents}
    assert "Frontend Developer" in agent_names
    assert "Backend Architect" in agent_names


def test_get_categories(mock_agents):
    """Test getting list of categories."""
    manager = AgentManager()
    categories = manager.get_categories()

    assert len(categories) == 2
    assert "engineering" in categories
    assert "design" in categories
    assert categories == sorted(categories)  # Should be sorted


def test_get_stats(mock_agents):
    """Test getting statistics."""
    manager = AgentManager()
    stats = manager.get_stats()

    assert stats["total_agents"] == 3
    assert stats["category_count"] == 2
    assert stats["categories"]["engineering"] == 2
    assert stats["categories"]["design"] == 1


def test_format_agent_list(mock_agents):
    """Test formatting agent list."""
    manager = AgentManager()
    output = manager.format_agent_list()

    assert "Engineering" in output
    assert "Design" in output
    assert "Frontend Developer" in output
    assert "UI Designer" in output


def test_activate_agent(mock_agents):
    """Test activating an agent."""
    manager = AgentManager()
    agent = manager.get_by_name("Frontend Developer")

    prompt = manager.activate_agent(agent)

    assert "Frontend Developer" in prompt
    assert len(prompt) > 0


def test_reload_agents(mock_agents):
    """Test reloading agents."""
    manager = AgentManager()
    initial_count = len(manager.agents)

    # Add a new agent
    new_agent_path = mock_agents / "engineering" / "devops.md"
    new_agent_path.write_text("""---
name: DevOps Engineer
description: CI/CD expert
---

# DevOps Engineer
""")

    # Reload
    manager.reload()

    assert len(manager.agents) == initial_count + 1
