import os
import yaml
import re
from jinja2 import Template, Environment, FileSystemLoader

class ARCEngine:
    def __init__(self, registry_path="registry", template_path="registry/templates"):
        self.registry_path = registry_path
        self.template_path = template_path
        self.jinja_env = Environment(loader=FileSystemLoader(template_path))

    def load_agent(self, agent_name):
        """
        Loads an agent's configuration and prompt template from the registry.
        Agents are stored as Markdown files with Frontmatter in registry/agents/.
        """
        agent_file = os.path.join(self.registry_path, "agents", f"{agent_name}.md")
        if not os.path.exists(agent_file):
            raise FileNotFoundError(f"Agent {agent_name} not found at {agent_file}")

        with open(agent_file, "r") as f:
            content = f.read()

        # Split Frontmatter and Content
        # Assuming typical Jekyll-style frontmatter enclosed in ---
        parts = re.split(r'^---\s*$', content, maxsplit=2, flags=re.MULTILINE)

        metadata = {}
        body = content

        if len(parts) == 3:
            # part[0] is empty string before first ---
            yaml_content = parts[1]
            body = parts[2]
            try:
                metadata = yaml.safe_load(yaml_content)
            except yaml.YAMLError as e:
                print(f"Error parsing YAML frontmatter for {agent_name}: {e}")

        return {
            "metadata": metadata,
            "body": body.strip()
        }

    def render_prompt(self, template_str, context):
        """
        Renders a Jinja2 template string with the provided context.
        """
        template = self.jinja_env.from_string(template_str)
        return template.render(**context)

    def extract_xml_blocks(self, text):
        """
        Extracts XML-like blocks from the text.
        Returns a dictionary where keys are tag names and values are content.
        Does not support nested tags of the same name properly with regex, but sufficient for simple blocks.
        """
        # Simple regex for top-level tags: <tag>content</tag>
        # capturing tag name and content (dotall)
        pattern = re.compile(r'<(\w+)>(.*?)</\1>', re.DOTALL)
        matches = pattern.findall(text)

        blocks = {}
        for tag, content in matches:
            if tag not in blocks:
                blocks[tag] = []
            blocks[tag].append(content.strip())

        return blocks

    def process_instructions(self, instructions_text):
        """
        Parses instructions to identify objectives, constraints, and tools.
        """
        blocks = self.extract_xml_blocks(instructions_text)
        return {
            "objectives": blocks.get("objective", []),
            "constraints": blocks.get("constraints", []),
            "tools": blocks.get("tools", []),
            "steps": blocks.get("step", [])
        }

if __name__ == "__main__":
    # Simple test
    engine = ARCEngine()
    print("ARCEngine initialized.")
