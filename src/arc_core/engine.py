import os
import yaml
import jinja2
import re
import datetime
from pathlib import Path
from typing import Dict, Any, List

# Approximate conversion rate for token counting
CHARS_PER_TOKEN = 4
MAX_CONTEXT_TOKENS = 8000  # Default max context window
FOLDING_THRESHOLD = 0.40   # 40%

class ARCEngine:
    """
    The Core Execution Engine for Project A.R.C.
    Handles parsing of agent definitions (Markdown + Frontmatter),
    context rendering via Jinja2, and managing the 'Ledger'.
    """

    def __init__(self, registry_path: str = "registry/agents", ledger_path: str = "thoughts", history_path: str = "history"):
        self.registry_path = Path(registry_path)
        self.ledger_path = Path(ledger_path)
        self.history_path = Path(history_path)

        # Ensure history directory exists
        self.history_path.mkdir(exist_ok=True)

        self.env = jinja2.Environment(
            loader=jinja2.FileSystemLoader(searchpath=os.getcwd()),
            undefined=jinja2.StrictUndefined
        )

    def load_agent(self, agent_name: str) -> Dict[str, Any]:
        """
        Loads an agent's Markdown definition file, extracting Frontmatter and Body.
        """
        agent_file = self.registry_path / f"{agent_name}.md"
        if not agent_file.exists():
            raise FileNotFoundError(f"Agent '{agent_name}' not found at {agent_file}")

        with open(agent_file, "r") as f:
            content = f.read()

        if content.startswith("---"):
            try:
                parts = content.split("---", 2)
                if len(parts) >= 3:
                    metadata = yaml.safe_load(parts[1])
                    template_content = parts[2].strip()
                    return {
                        "metadata": metadata,
                        "template": template_content,
                        "raw": content
                    }
            except Exception as e:
                raise ValueError(f"Failed to parse frontmatter for {agent_name}: {e}")

        return {
            "metadata": {},
            "template": content,
            "raw": content
        }

    def render_prompt(self, agent_name: str, context: Dict[str, Any] = None) -> str:
        """
        Renders the agent's system prompt using Jinja2, injecting context from the Ledger.
        Also checks context economy (token usage) and saves the prompt to history.
        """
        if context is None:
            context = {}

        agent_data = self.load_agent(agent_name)
        template_str = agent_data["template"]

        ledger_state = self._read_ledger()
        full_context = {**ledger_state, **context, "agent": agent_data["metadata"]}

        try:
            template = self.env.from_string(template_str)
            rendered = template.render(**full_context)

            # Check Context Economy
            self._check_context_economy(rendered)

            # Save to History
            self._log_prompt_to_history(agent_name, rendered)

            return rendered
        except jinja2.TemplateError as e:
            raise ValueError(f"Jinja rendering failed for {agent_name}: {e}")

    def _read_ledger(self) -> Dict[str, Any]:
        """
        Reads the current state from the Ledger (thoughts/ directory).
        """
        return {"project_name": "Project A.R.C."}

    def _check_context_economy(self, prompt: str):
        """
        Calculates token usage and raises a warning/flag if the 40% threshold is reached.
        """
        token_count = len(prompt) / CHARS_PER_TOKEN
        usage_ratio = token_count / MAX_CONTEXT_TOKENS

        if usage_ratio >= FOLDING_THRESHOLD:
            # In a real system, this might trigger an exception or a specific return code.
            # For now, we log/print to stderr (or just acknowledge it).
            print(f"[A.R.C. WARNING] Context Economy Alert: Usage at {usage_ratio:.1%} (Threshold: {FOLDING_THRESHOLD:.0%}). Consider Folding.")

    def _log_prompt_to_history(self, agent_name: str, prompt_content: str):
        """
        Saves the rendered prompt to the history directory with a timestamp.
        """
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{timestamp}_{agent_name}_prompt.md"
        filepath = self.history_path / filename

        try:
            with open(filepath, "w") as f:
                f.write(prompt_content)
        except Exception as e:
            print(f"[A.R.C. ERROR] Failed to save prompt history: {e}")

    def parse_xml_instructions(self, response_text: str) -> Dict[str, Any]:
        """
        Parses XML blocks from an agent's response.
        Extracts <plan> blocks and converts them to structured dictionaries.
        """
        parsed_data = {}

        # Regex to find <plan>...</plan> blocks
        plan_match = re.search(r'<plan>(.*?)</plan>', response_text, re.DOTALL)
        if plan_match:
            plan_content = plan_match.group(1)
            steps = []

            # Extract individual <step> blocks
            step_matches = re.finditer(r'<step>(.*?)</step>', plan_content, re.DOTALL)
            for step in step_matches:
                step_text = step.group(1)

                # Extract fields within step
                agent = self._extract_tag(step_text, "agent")
                instruction = self._extract_tag(step_text, "instruction")
                expected = self._extract_tag(step_text, "expected_output")

                steps.append({
                    "agent": agent,
                    "instruction": instruction,
                    "expected_output": expected
                })

            parsed_data["plan"] = steps

        return parsed_data

    def _extract_tag(self, text: str, tag: str) -> str:
        """Helper to extract content of a simple tag."""
        match = re.search(f'<{tag}>(.*?)</{tag}>', text, re.DOTALL)
        return match.group(1).strip() if match else None
