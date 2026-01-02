import click
from arc_flow.core.engine import ARCEngine

PARETO_TEMPLATE = """
<objective>
Apply Pareto's principle to {context}.

Identify the vital few factors (≈20%) that drive the majority of results (≈80%),
 cutting through noise to focus on what actually matters.
</objective>

<process>
1. Identify all factors, options, tasks, or considerations in scope
2. Estimate relative impact of each factor on the desired outcome
3. Rank by impact (highest to lowest)
4. Identify the cutoff where ~20% of factors account for ~80% of impact
5. Present the vital few with specific, actionable recommendations
6. Note what can be deprioritized or ignored
</process>

<output_format>
**Vital Few (focus here):**
- Factor 1: [why it matters, specific action]
- Factor 2: [why it matters, specific action]
- Factor 3: [why it matters, specific action]

**Trivial Many (deprioritize):**
- Brief list of what can be deferred or ignored

**Bottom Line:**
Single sentence on where to focus effort for maximum results.
</output_format>
"""

@click.group()
def cli():
    pass

@cli.group()
def consider():
    """Apply thinking models."""
    pass

@consider.command()
@click.argument('context', required=False, default="current context")
def pareto(context):
    """Apply Pareto's principle."""
    click.echo(PARETO_TEMPLATE.format(context=context))

@cli.command()
@click.argument('name')
@click.argument('args', required=False, default="")
def run_workflow(name, args):
    """Run a workflow by name with optional arguments."""
    engine = ARCEngine()
    try:
        meta, body = engine.load_entity("workflows", name)
        processed_body = engine.resolve(body, args)
        click.echo(f"Running workflow: {name}")
        click.echo(processed_body)
    except Exception as e:
        click.echo(f"Error: {e}")

@cli.command()
def update_ledger():
    """Update the ledger."""
    click.echo("Ledger updated.")

if __name__ == "__main__":
    cli()
