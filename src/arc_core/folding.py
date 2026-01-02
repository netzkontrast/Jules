
def fold_context(engine, content, threshold=0.4, max_tokens=1000):
    """
    Simulates the "Origami Protocol" / Context Folding.

    In a real implementation, this would count tokens.
    Here, we use a simple length heuristic or just check if a flag is set.

    If the context is too large, it returns a prompt to generate a SUMMARY.md.
    """
    # Placeholder for token counting
    estimated_tokens = len(content) / 4

    if estimated_tokens > (max_tokens * threshold):
        return True, "Context usage high. Please generate a SUMMARY.md folding previous details into 'Fact-Tokens' and clearing detailed history."

    return False, ""

def generate_summary_prompt(current_context):
    return f"""
    <objective>
    Summarize the current state and progress.
    Retain key architectural decisions and "Fact-Tokens".
    Discard transient reasoning and detailed logs.
    Output format: Markdown with a "Fact-Tokens" section.
    </objective>

    Context to summarize:
    {current_context}
    """
