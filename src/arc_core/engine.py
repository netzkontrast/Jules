import os
import yaml
import re
from jinja2 import Environment, FileSystemLoader, select_autoescape

class ARCEngine:
    def __init__(self, registry_path="registry/agents", thoughts_path="thoughts"):
        self.registry_path = registry_path
        self.thoughts_path = thoughts_path
        self.jinja_env = Environment(
            loader=FileSystemLoader(self.registry_path),
            autoescape=select_autoescape(['html', 'xml'])
        )

    def load_agent(self, agent_name):
        """
        Loads an agent's definition from the registry.
        Parses YAML frontmatter and returns the metadata and body.
        """
        filename = f"{agent_name}.md"
        filepath = os.path.join(self.registry_path, filename)

        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Agent '{agent_name}' not found in registry.")

        with open(filepath, "r") as f:
            content = f.read()

        # Parse Frontmatter
        # Assuming frontmatter is between first two '---'
        frontmatter = {}
        body = content

        parts = re.split(r'^---\s*$', content, maxsplit=2, flags=re.MULTILINE)
        if len(parts) >= 3:
            # parts[0] is usually empty if file starts with ---
            # parts[1] is yaml
            # parts[2] is body
            try:
                frontmatter = yaml.safe_load(parts[1])
                body = parts[2]
            except yaml.YAMLError as e:
                print(f"Error parsing YAML for agent {agent_name}: {e}")

        return {
            "meta": frontmatter,
            "template_content": body,
            "filename": filename
        }

    def render_agent_prompt(self, agent_name, context=None):
        """
        Renders the agent's system prompt using Jinja2.
        Context usually comes from the Ledger (thoughts).
        """
        if context is None:
            context = {}

        agent_data = self.load_agent(agent_name)

        # We can't use jinja's get_template directly if we want to separate frontmatter first.
        # So we use from_string on the body.
        template = self.jinja_env.from_string(agent_data["template_content"])
        rendered_body = template.render(**context)

        # Parse XML blocks from the rendered body
        xml_blocks = self.extract_xml_blocks(rendered_body)

        return {
            "meta": agent_data["meta"],
            "prompt": rendered_body,
            "instructions": xml_blocks
        }

    def extract_xml_blocks(self, text):
        """
        Extracts content within specific XML tags like <objective>, <constraints>, <tools>.
        Returns a dictionary of tag -> content.
        """
        tags = ["objective", "constraints", "tools", "step"]
        extracted = {}

        for tag in tags:
            # Regex to capture content inside <tag>...</tag>
            # DOTALL so . matches newlines
            pattern = f"<{tag}>(.*?)</{tag}>"
            match = re.search(pattern, text, re.DOTALL | re.IGNORECASE)
            if match:
                extracted[tag] = match.group(1).strip()

        return extracted

    def read_ledger(self):
        """
        Reads the current state of the Ledger (thoughts).
        For now, maybe just reads a specific file or all of them.
        """
        # Placeholder for reading memory/thoughts
        pass

    def check_context_limit(self, context_text, limit=4000):
        """
        Checks if the context usage exceeds the threshold (e.g. 40% of max tokens).
        This is a stub for the 'Context Economy' logic.
        """
        # Very rough estimation: 1 token ~= 4 characters
        token_count = len(context_text) / 4
        usage_ratio = token_count / limit

        if usage_ratio > 0.4:
            return True, f"Context usage at {usage_ratio:.1%}. Folding required."
        return False, f"Context usage at {usage_ratio:.1%}."
