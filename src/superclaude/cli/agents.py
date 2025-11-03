"""
CLI commands for agency agent management.
"""

import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markdown import Markdown

from ..agency import AgentManager


console = Console()


@click.group()
def agents():
    """Manage and interact with agency agents."""
    pass


@agents.command()
@click.option('--category', '-c', help='Filter by category')
@click.option('--verbose', '-v', is_flag=True, help='Show detailed information')
def list(category: str, verbose: bool):
    """List all available agents."""
    manager = AgentManager()

    if category:
        agent_list = manager.get_by_category(category)
        title = f"Agents in category: {category}"
    else:
        agent_list = manager.agents
        title = "All Available Agents"

    if not agent_list:
        console.print("[yellow]No agents found.[/yellow]")
        return

    if verbose:
        # Detailed view with table
        table = Table(title=title, show_header=True, header_style="bold magenta")
        table.add_column("Name", style="cyan", no_wrap=True)
        table.add_column("Category", style="green")
        table.add_column("Description", style="white")
        table.add_column("Color", style="yellow")

        for agent in sorted(agent_list, key=lambda a: (a.category or '', a.name)):
            table.add_row(
                agent.name,
                agent.category or 'uncategorized',
                agent.description[:80] + '...' if len(agent.description) > 80 else agent.description,
                agent.color or '-'
            )

        console.print(table)
    else:
        # Simple formatted list
        output = manager.format_agent_list(agent_list)
        console.print(output)


@agents.command()
def categories():
    """List all available categories."""
    manager = AgentManager()
    cats = manager.get_categories()

    if not cats:
        console.print("[yellow]No categories found.[/yellow]")
        return

    table = Table(title="Available Categories", show_header=True, header_style="bold magenta")
    table.add_column("Category", style="cyan")
    table.add_column("Agent Count", style="green", justify="right")

    for cat in cats:
        agent_count = len(manager.get_by_category(cat))
        table.add_row(cat, str(agent_count))

    console.print(table)


@agents.command()
@click.argument('query')
def search(query: str):
    """Search agents by name, description, or category."""
    manager = AgentManager()
    results = manager.search(query)

    if not results:
        console.print(f"[yellow]No agents found matching: {query}[/yellow]")
        return

    console.print(f"\n[bold]Found {len(results)} agent(s) matching '{query}':[/bold]\n")

    for agent in results:
        console.print(f"[cyan]{agent.name}[/cyan] ({agent.category or 'uncategorized'})")
        console.print(f"  {agent.description}")
        console.print()


@agents.command()
@click.argument('name')
@click.option('--output', '-o', help='Save agent prompt to file')
def show(name: str, output: str):
    """Show detailed information about an agent."""
    manager = AgentManager()
    agent = manager.get_by_name(name)

    if not agent:
        console.print(f"[red]Agent not found: {name}[/red]")
        console.print("\n[yellow]Use 'superclaude agents list' to see all available agents.[/yellow]")
        return

    # Display agent info
    info = f"""
**Name**: {agent.name}
**Category**: {agent.category or 'uncategorized'}
**Color**: {agent.color or 'none'}
**Description**: {agent.description}
**File**: {agent.file_path}
"""

    console.print(Panel(Markdown(info), title=f"Agent: {agent.name}", border_style="cyan"))

    if output:
        # Save prompt to file
        from pathlib import Path
        output_path = Path(output)
        output_path.write_text(agent.get_prompt(), encoding='utf-8')
        console.print(f"\n[green]Agent prompt saved to: {output_path}[/green]")
    else:
        # Display prompt preview
        prompt = agent.get_prompt()
        preview = prompt[:500] + '...' if len(prompt) > 500 else prompt

        console.print("\n[bold]Agent Prompt Preview:[/bold]")
        console.print(Panel(Markdown(preview), border_style="dim"))
        console.print(f"\n[dim]Use --output to save full prompt to file[/dim]")


@agents.command()
def stats():
    """Show statistics about loaded agents."""
    manager = AgentManager()
    stats_data = manager.get_stats()

    console.print("\n[bold]Agency Agents Statistics[/bold]\n")

    table = Table(show_header=False)
    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="green", justify="right")

    table.add_row("Total Agents", str(stats_data['total_agents']))
    table.add_row("Categories", str(stats_data['category_count']))
    table.add_row("Directories Searched", str(stats_data['directories_searched']))

    console.print(table)

    console.print("\n[bold]Agents by Category:[/bold]\n")

    cat_table = Table(show_header=True, header_style="bold magenta")
    cat_table.add_column("Category", style="cyan")
    cat_table.add_column("Count", style="green", justify="right")

    for category in sorted(stats_data['categories'].keys()):
        count = stats_data['categories'][category]
        cat_table.add_row(category, str(count))

    console.print(cat_table)


@agents.command()
@click.argument('name')
def activate(name: str):
    """Get activation prompt for an agent."""
    manager = AgentManager()
    agent = manager.get_by_name(name)

    if not agent:
        console.print(f"[red]Agent not found: {name}[/red]")
        return

    prompt = manager.activate_agent(agent)

    console.print(Panel(
        Markdown(prompt),
        title=f"🎭 Activating Agent: {agent.name}",
        border_style="cyan"
    ))

    console.print("\n[dim]Copy the above content to activate this agent in Claude Code[/dim]")
