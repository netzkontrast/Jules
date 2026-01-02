import click
import os
import sys
from src.arc_core.engine import ARCEngine
from src.arc_core.folding import fold_context

@click.group()
def cli():
    """A.R.C. Operating System CLI"""
    pass

@cli.command()
@click.argument('user_input', required=False)
def specify(user_input):
    """
    Starts the Specify phase. Translates user idea into XML specification.
    """
    if not user_input:
        user_input = click.prompt("Please enter your project idea")

    engine = ARCEngine()

    try:
        agent = engine.load_agent("navigator")
    except FileNotFoundError as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)

    # Render the prompt
    context = {"user_input": user_input}
    prompt = engine.render_prompt(agent["body"], context)

    click.echo(f"\n--- Agent: {agent['metadata'].get('name', 'Unknown')} ---")
    click.echo(f"--- Role: {agent['metadata'].get('role', 'Unknown')} ---\n")

    click.echo("Thinking... (Simulated LLM Call)")

    # In a real system, we would call the LLM here with `prompt`.
    # For this task, we will simulate the output or just print the prompt to show it works.

    # Simulate Output
    print("-" * 20 + " PROMPT SENT TO LLM " + "-" * 20)
    print(prompt)
    print("-" * 60)

    # Check for folding need (hypothetically, using the prompt length)
    needs_folding, fold_msg = fold_context(engine, prompt)
    if needs_folding:
        click.echo(f"\n[SYSTEM ALERT] {fold_msg}")

if __name__ == "__main__":
    cli()
