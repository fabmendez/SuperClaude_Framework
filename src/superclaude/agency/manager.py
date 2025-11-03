"""
Manager for agency agents - search, filter, and activate.
"""

from typing import List, Optional, Dict
from pathlib import Path

from .agent import Agent
from .loader import AgentLoader


class AgentManager:
    """Manage collection of agency agents."""

    def __init__(self):
        """Initialize agent manager."""
        self.loader = AgentLoader()
        self._agents: Optional[List[Agent]] = None

    @property
    def agents(self) -> List[Agent]:
        """Get all loaded agents (lazy load)."""
        if self._agents is None:
            self._agents = self.loader.load_all_agents()
        return self._agents

    def reload(self) -> List[Agent]:
        """Reload all agents from directories."""
        self._agents = self.loader.load_all_agents()
        return self._agents

    def search(self, query: str) -> List[Agent]:
        """
        Search agents by name, description, or category.

        Args:
            query: Search query (case-insensitive)

        Returns:
            List of matching agents
        """
        query_lower = query.lower()
        results = []

        for agent in self.agents:
            if (
                query_lower in agent.name.lower()
                or query_lower in agent.description.lower()
                or (agent.category and query_lower in agent.category.lower())
                or any(query_lower in tag.lower() for tag in agent.metadata.tags)
            ):
                results.append(agent)

        return results

    def get_by_name(self, name: str) -> Optional[Agent]:
        """
        Get agent by exact name.

        Args:
            name: Agent name

        Returns:
            Agent or None if not found
        """
        for agent in self.agents:
            if agent.name.lower() == name.lower():
                return agent
        return None

    def get_by_category(self, category: str) -> List[Agent]:
        """
        Get all agents in a category.

        Args:
            category: Category name (engineering, design, marketing, etc.)

        Returns:
            List of agents in the category
        """
        category_lower = category.lower()
        return [
            agent for agent in self.agents
            if agent.category and agent.category.lower() == category_lower
        ]

    def get_categories(self) -> List[str]:
        """
        Get list of all available categories.

        Returns:
            Sorted list of unique categories
        """
        categories = set()
        for agent in self.agents:
            if agent.category:
                categories.add(agent.category)

        return sorted(categories)

    def get_stats(self) -> Dict[str, any]:
        """
        Get statistics about loaded agents.

        Returns:
            Dictionary with agent statistics
        """
        categories = {}
        for agent in self.agents:
            category = agent.category or 'uncategorized'
            categories[category] = categories.get(category, 0) + 1

        return {
            'total_agents': len(self.agents),
            'categories': categories,
            'category_count': len(categories),
            'directories_searched': len(self.loader.get_default_directories()),
        }

    def format_agent_list(self, agents: Optional[List[Agent]] = None) -> str:
        """
        Format agent list for display.

        Args:
            agents: List of agents to format (defaults to all agents)

        Returns:
            Formatted string representation
        """
        if agents is None:
            agents = self.agents

        if not agents:
            return "No agents found."

        # Group by category
        by_category: Dict[str, List[Agent]] = {}
        for agent in agents:
            category = agent.category or 'Uncategorized'
            if category not in by_category:
                by_category[category] = []
            by_category[category].append(agent)

        # Format output
        lines = []
        for category in sorted(by_category.keys()):
            category_agents = by_category[category]
            lines.append(f"\n### {category.title()} ({len(category_agents)} agents)")
            for agent in sorted(category_agents, key=lambda a: a.name):
                color_indicator = f"[{agent.color}]" if agent.color else ""
                lines.append(f"  - {agent.name} {color_indicator}")
                lines.append(f"    {agent.description}")

        return "\n".join(lines)

    def activate_agent(self, agent: Agent) -> str:
        """
        Get the activation prompt for an agent.

        Args:
            agent: Agent to activate

        Returns:
            Full agent personality prompt
        """
        return agent.get_prompt()
