"""
Agent data model for agency agents.
"""

from dataclasses import dataclass, field
from typing import Optional
from pathlib import Path


@dataclass
class AgentMetadata:
    """Metadata extracted from agent frontmatter."""

    name: str
    description: str
    color: Optional[str] = None
    category: Optional[str] = None
    tags: list[str] = field(default_factory=list)
    specialty: Optional[str] = None
    when_to_use: Optional[str] = None


@dataclass
class Agent:
    """Represents a specialized agency agent."""

    metadata: AgentMetadata
    content: str
    file_path: Path

    @property
    def name(self) -> str:
        """Agent name."""
        return self.metadata.name

    @property
    def description(self) -> str:
        """Agent description."""
        return self.metadata.description

    @property
    def category(self) -> Optional[str]:
        """Agent category (engineering, design, marketing, etc.)."""
        return self.metadata.category

    @property
    def color(self) -> Optional[str]:
        """Agent color identifier."""
        return self.metadata.color

    def get_prompt(self) -> str:
        """Get the full agent prompt/personality."""
        return self.content

    def to_dict(self) -> dict:
        """Convert agent to dictionary representation."""
        return {
            "name": self.name,
            "description": self.description,
            "category": self.category,
            "color": self.color,
            "tags": self.metadata.tags,
            "specialty": self.metadata.specialty,
            "when_to_use": self.metadata.when_to_use,
            "file_path": str(self.file_path),
        }

    def __str__(self) -> str:
        """String representation of the agent."""
        return f"{self.name} ({self.category or 'uncategorized'}): {self.description}"
