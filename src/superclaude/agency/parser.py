"""
Parser for agency agent markdown files.
"""

import re
from pathlib import Path
from typing import Optional

from .agent import Agent, AgentMetadata


class AgentParser:
    """Parse agency agent markdown files with frontmatter."""

    FRONTMATTER_PATTERN = re.compile(
        r'^---\s*\n(.*?)\n---\s*\n(.*)$',
        re.DOTALL | re.MULTILINE
    )

    @classmethod
    def parse_file(cls, file_path: Path) -> Optional[Agent]:
        """
        Parse an agent markdown file.

        Args:
            file_path: Path to the agent markdown file

        Returns:
            Agent instance or None if parsing fails
        """
        try:
            content = file_path.read_text(encoding='utf-8')
            return cls.parse_content(content, file_path)
        except Exception as e:
            print(f"Error parsing agent file {file_path}: {e}")
            return None

    @classmethod
    def parse_content(cls, content: str, file_path: Path) -> Optional[Agent]:
        """
        Parse agent content with frontmatter.

        Args:
            content: Markdown content with frontmatter
            file_path: Path to the original file

        Returns:
            Agent instance or None if parsing fails
        """
        match = cls.FRONTMATTER_PATTERN.match(content)
        if not match:
            # No frontmatter found
            return None

        frontmatter_text = match.group(1)
        body_text = match.group(2)

        metadata = cls._parse_frontmatter(frontmatter_text, file_path)
        if not metadata:
            return None

        return Agent(
            metadata=metadata,
            content=body_text.strip(),
            file_path=file_path
        )

    @classmethod
    def _parse_frontmatter(cls, frontmatter: str, file_path: Path) -> Optional[AgentMetadata]:
        """
        Parse YAML-like frontmatter.

        Args:
            frontmatter: Frontmatter text
            file_path: Path to extract category from

        Returns:
            AgentMetadata or None if required fields are missing
        """
        data = {}

        # Simple key-value parser (no full YAML parser needed for basic cases)
        for line in frontmatter.split('\n'):
            line = line.strip()
            if not line or ':' not in line:
                continue

            key, _, value = line.partition(':')
            key = key.strip()
            value = value.strip()

            # Remove quotes if present
            if value.startswith('"') and value.endswith('"'):
                value = value[1:-1]
            elif value.startswith("'") and value.endswith("'"):
                value = value[1:-1]

            data[key] = value

        # Required fields
        if 'name' not in data or 'description' not in data:
            return None

        # Extract category from file path (e.g., engineering/agent.md -> engineering)
        category = None
        if len(file_path.parts) > 1:
            parent_dir = file_path.parts[-2]
            if parent_dir not in ['agency', 'agents', '.']:
                category = parent_dir

        # Parse description for specialty/when_to_use if available
        description = data['description']
        specialty = None
        when_to_use = None

        # Some descriptions have format: "Specialty | When to use"
        if ' - ' in description:
            parts = description.split(' - ', 1)
            if len(parts) == 2:
                specialty = parts[0].strip()
                when_to_use = parts[1].strip()

        return AgentMetadata(
            name=data['name'],
            description=description,
            color=data.get('color'),
            category=category,
            tags=data.get('tags', '').split(',') if 'tags' in data else [],
            specialty=specialty,
            when_to_use=when_to_use,
        )
