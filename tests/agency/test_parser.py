"""Tests for agency agent parser."""

import pytest
from pathlib import Path
from superclaude.agency.parser import AgentParser
from superclaude.agency.agent import Agent, AgentMetadata


def test_parse_valid_agent_file(tmp_path):
    """Test parsing a valid agent file."""
    agent_content = """---
name: Test Agent
description: A test agent for testing
color: blue
---

# Test Agent Personality

You are a test agent.
"""
    agent_file = tmp_path / "test-agent.md"
    agent_file.write_text(agent_content)

    agent = AgentParser.parse_file(agent_file)

    assert agent is not None
    assert agent.name == "Test Agent"
    assert agent.description == "A test agent for testing"
    assert agent.color == "blue"
    assert "You are a test agent" in agent.content


def test_parse_missing_frontmatter(tmp_path):
    """Test parsing file without frontmatter."""
    agent_content = """# Test Agent

No frontmatter here.
"""
    agent_file = tmp_path / "test-agent.md"
    agent_file.write_text(agent_content)

    agent = AgentParser.parse_file(agent_file)

    assert agent is None


def test_parse_missing_required_fields(tmp_path):
    """Test parsing with missing required fields."""
    agent_content = """---
color: blue
---

# Test Agent
"""
    agent_file = tmp_path / "test-agent.md"
    agent_file.write_text(agent_content)

    agent = AgentParser.parse_file(agent_file)

    assert agent is None


def test_parse_category_from_path(tmp_path):
    """Test extracting category from file path."""
    (tmp_path / "engineering").mkdir()
    agent_content = """---
name: Engineering Agent
description: An engineering agent
---

# Engineering Agent
"""
    agent_file = tmp_path / "engineering" / "test-agent.md"
    agent_file.write_text(agent_content)

    agent = AgentParser.parse_file(agent_file)

    assert agent is not None
    assert agent.category == "engineering"


def test_parse_quoted_values(tmp_path):
    """Test parsing quoted frontmatter values."""
    agent_content = """---
name: "Test Agent"
description: 'A test agent with quotes'
color: "cyan"
---

# Test Agent
"""
    agent_file = tmp_path / "test-agent.md"
    agent_file.write_text(agent_content)

    agent = AgentParser.parse_file(agent_file)

    assert agent is not None
    assert agent.name == "Test Agent"
    assert agent.description == "A test agent with quotes"
    assert agent.color == "cyan"


def test_parse_multiline_description(tmp_path):
    """Test parsing description with line breaks."""
    agent_content = """---
name: Test Agent
description: Specialty information\n  - Key point 1\n  - Key point 2
color: green
---

# Test Agent
"""
    agent_file = tmp_path / "test-agent.md"
    agent_file.write_text(agent_content)

    agent = AgentParser.parse_file(agent_file)

    assert agent is not None
    assert "Specialty information" in agent.description
