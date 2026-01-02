import click
import os
from src.arc_core.engine import ARCEngine

@click.group()
def cli():
    """A.R.C. Operating System CLI"""
    pass

@cli.command()
@click.argument('request', nargs=-1)
def specify(request):
    """
    Starts the 'Specify' workflow.
    Transforms a user idea into a formal specification.
    """
    user_request = " ".join(request)
    if not user_request:
        click.echo("Please provide a request.")
        return

    engine = ARCEngine()

    # 1. Load Navigator Agent
    click.echo(f"Initializing Specification for: {user_request}")

    try:
        # Render the prompt for the Navigator
        prompt = engine.render_prompt("navigator", context={
            "user_request": user_request,
            "project_state": "Initial Bootstrap"
        })

        click.echo("\n--- GENERATED NAVIGATOR PROMPT ---\n")
        click.echo(prompt)
        click.echo("\n----------------------------------\n")

        # In a real scenario, this prompt would be sent to the LLM.
        # Here we simulate the Handoff.
        click.echo("[System] Prompt ready for LLM execution.")

    except Exception as e:
        click.echo(f"Error: {e}")

if __name__ == '__main__':
    cli()
