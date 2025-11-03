"""
SuperClaude Agency Agents Module

Provides management and integration for specialized AI agent personalities.
Inspired by the agency-agents project, this module enables dynamic loading,
searching, and activation of specialized agent personas for different tasks.
"""

from .agent import Agent, AgentMetadata
from .parser import AgentParser
from .loader import AgentLoader
from .manager import AgentManager

__all__ = [
    "Agent",
    "AgentMetadata",
    "AgentParser",
    "AgentLoader",
    "AgentManager",
]
