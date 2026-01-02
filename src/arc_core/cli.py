import click
import os
from .engine import ARCEngine

@click.group()
def cli():
    """A.R.C. Operating System CLI"""
    pass

@cli.command()
@click.argument('prompt')
def specify(prompt):
    """
    Starts the SDD 'Specify' phase with the Navigator agent.
    """
    click.echo(f"Initializing Specification Phase with prompt: {prompt}")

    engine = ARCEngine()

    try:
        # Load Navigator agent
        agent_name = "navigator"

        # In a real scenario, context would come from the Ledger/Memory
        context = {
            "task_description": prompt,
            "context_summary": "Initial project state."
        }

        result = engine.render_agent_prompt(agent_name, context)

        click.echo(f"\n--- Agent: {result['meta'].get('name', 'Unknown')} ---")
        click.echo(f"Objective: {result['instructions'].get('objective', 'No objective found')}")

        # Here we would normally interact with the LLM API.
        # For this prototype, we just show the rendered prompt logic.
        click.echo("\n--- Rendered Prompt (Preview) ---")
        # Truncate for display
        preview = result['prompt'][:500] + "..." if len(result['prompt']) > 500 else result['prompt']
        click.echo(preview)

        click.echo("\nSpecification initialized. (LLM interaction simulation)")

    except Exception as e:
        click.echo(f"Error: {e}")

if __name__ == '__main__':
    cli()
