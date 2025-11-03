"""
Loader for agency agents from directories.
"""

from pathlib import Path
from typing import List, Optional

from .agent import Agent
from .parser import AgentParser


class AgentLoader:
    """Load agency agents from directories."""

    def __init__(self):
        """Initialize agent loader."""
        self.parser = AgentParser()

    def load_from_directory(self, directory: Path, recursive: bool = True) -> List[Agent]:
        """
        Load all agents from a directory.

        Args:
            directory: Directory containing agent markdown files
            recursive: Whether to search subdirectories

        Returns:
            List of loaded agents
        """
        if not directory.exists() or not directory.is_dir():
            return []

        agents = []
        pattern = "**/*.md" if recursive else "*.md"

        for file_path in directory.glob(pattern):
            # Skip README and other non-agent files
            if file_path.name.upper() in ['README.MD', 'CONTRIBUTING.MD', 'LICENSE.MD']:
                continue

            agent = AgentParser.parse_file(file_path)
            if agent:
                agents.append(agent)

        return agents

    def load_from_multiple_directories(self, directories: List[Path]) -> List[Agent]:
        """
        Load agents from multiple directories.

        Args:
            directories: List of directories to search

        Returns:
            Combined list of agents from all directories
        """
        all_agents = []
        for directory in directories:
            agents = self.load_from_directory(directory)
            all_agents.extend(agents)

        return all_agents

    def get_default_directories(self) -> List[Path]:
        """
        Get default directories to search for agents.

        Returns:
            List of default agent directories
        """
        directories = []

        # 1. Built-in agents (shipped with SuperClaude)
        builtin_dir = Path(__file__).parent.parent.parent.parent / "plugins" / "superclaude" / "agents" / "agency"
        if builtin_dir.exists():
            directories.append(builtin_dir)

        # 2. User agents in ~/.claude/agents/agency/
        user_home = Path.home()
        user_dir = user_home / ".claude" / "agents" / "agency"
        if user_dir.exists():
            directories.append(user_dir)

        # 3. Project-local agents (if in a git repo)
        try:
            # Try to find .claude-plugin or .claude directory
            project_dirs = [
                Path.cwd() / ".claude" / "agents" / "agency",
                Path.cwd() / "agents" / "agency",
            ]
            for project_dir in project_dirs:
                if project_dir.exists():
                    directories.append(project_dir)
                    break
        except Exception:
            pass

        return directories

    def load_all_agents(self) -> List[Agent]:
        """
        Load all agents from default directories.

        Returns:
            List of all available agents
        """
        directories = self.get_default_directories()
        return self.load_from_multiple_directories(directories)
