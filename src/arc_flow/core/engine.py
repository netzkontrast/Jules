import re
import yaml
from pathlib import Path

class ARCEngine:
    def __init__(self, registry_path="registry"):
        self.registry = Path(registry_path)

    def _parse_md(self, content):
        """Extrahiert Frontmatter und Body."""
        match = re.match(r"^---\n(.*?)\n---\n(.*)", content, re.DOTALL)
        if match:
            return yaml.safe_load(match.group(1)), match.group(2).strip()
        return {}, content.strip()

    def resolve(self, template, args="", context={}):
        """
        Substituiert Variablen wie im Original: $ARGUMENTS, $1, $2.
        Erweitert um Jinja2 Support für komplexe Logik.
        """
        processed = template.replace("$ARGUMENTS", args)
        # Positional args $1, $2...
        if args:
            for i, arg in enumerate(args.split()):
                processed = processed.replace(f"${i+1}", arg)
        return processed

    def load_entity(self, category, name):
        """Lädt Agenten, Skills oder Workflows aus der Registry."""
        path = self.registry / category / f"{name}.md"
        if not path.exists():
            raise FileNotFoundError(f"{name} nicht in {category} gefunden.")
        return self._parse_md(path.read_text())
