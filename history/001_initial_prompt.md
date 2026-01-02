Das hier ist der **Master-Blueprint** für Jules. Wir nehmen die DNA aus dem ursprünglichen Repository [Gemini-cli-Jules-starter](https://github.com/netzkontrast/Gemini-cli-Jules-starter/tree/main), destillieren die besten Konzepte (Origami Protocol, Markdown-basierte Agenten-Steuerung, Ledger-System) und gießen sie in eine hochmoderne, refactored Architektur.

Das Ziel: Ein **Cognitive OS**, das nicht nur Code schreibt, sondern seinen eigenen Denkprozess verwaltet.

---

# 🚀 Project A.R.C. (Agentic Recursive Context)

Dieses Projekt ist die radikale Neuentwicklung des Jules-Starters. Es trennt strikt zwischen **Engine** (Logik), **Registry** (Fähigkeiten) und **State** (Gedächtnis).

## 🛠 Teil 1: Das Fundament (Jules' erste Tat)

Bevor Jules den ersten Agenten startet, muss die Umgebung stehen. Das ist die „Environment First“-Direktive.

### 1. `setup.py` (Installation & CLI)

Wir nutzen `click` für die CLI, genau wie im Original, aber vereinheitlicht.

```python
from setuptools import setup, find_packages

setup(
    name="arc-flow",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "click",
        "jinja2",
        "pyyaml",
        "rich",
        "toml",
    ],
    entry_points={
        "console_scripts": [
            "arc=arc_flow.main:cli",
        ],
    },
)

```

### 2. `bootstrap.py` (Der physische Nucleus)

Dieses Skript baut die Struktur, die für das Context-Management überlebenswichtig ist.

```python
import os
from pathlib import Path

def setup_arc():
    dirs = [
        "src/arc_flow/core",      # Die Engine-Logik
        "registry/agents",        # Agenten-Definitionen (MD)
        "registry/skills",        # Skills (MD/XML)
        "registry/workflows",     # SDD Workflows
        "sessions",               # Aktive Prompt-Dateien
        "thoughts/ledgers",       # Persistenter State
        "thoughts/handoffs",      # Kontext-Folding
        "specs/constitution"      # Governance
    ]
    for d in dirs:
        Path(d).mkdir(parents=True, exist_ok=True)

    # Erstelle die Constitution falls leer
    if not os.path.exists("specs/constitution/CONSTITUTION.md"):
        Path("specs/constitution/CONSTITUTION.md").write_text("# Project Constitution\n\n- Truth in State\n- Context Economy")

if __name__ == "__main__":
    setup_arc()

```

---

## ⚖️ Teil 2: Die Governance (`CONSTITUTION.md`)

Platziere dies in `specs/constitution/CONSTITUTION.md`. Es ist die oberste Direktive für die KI.

```markdown
# 📜 Die A.R.C. Constitution v1.0

## §1 Der Ledger ist Gesetz
Keine Aktion ohne Eintrag im `thoughts/ledgers/`. Der Ledger dokumentiert Entscheidungen, nicht nur Code-Änderungen.

## §2 Rekursive Abstraktion
Wenn das Kontextfenster (Tokens) zu 40% gefüllt ist, muss der Agent eine `handoff`-Aktion triggern:
1. Zusammenfassung des bisherigen Fortschritts.
2. Extraktion der "Vital Few" (Pareto) für den nächsten Schritt.
3. Archivierung der aktuellen Session.

## §3 Werkzeug-Kapselung
Agenten kommunizieren nur über XML-Tags (<objective>, <context>, <call>). Markdown dient nur der Struktur, XML dient der Instruktion.

## §4 SDD-Zwang
Jedes Feature startet mit `/specify` (01), gefolgt von `/plan` (02). Code wird erst in Phase 04 geschrieben.

```

---

## 🧠 Teil 3: Die Engine (`src/arc_flow/core/engine.py`)

Hier übernehmen wir die Logik aus deinem alten Repo (Substitutions, Frontmatter), machen sie aber robuster.

```python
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
        for i, arg in enumerate(args.split()):
            processed = processed.replace(f"${i+1}", arg)
        return processed

    def load_entity(self, category, name):
        """Lädt Agenten, Skills oder Workflows aus der Registry."""
        path = self.registry / category / f"{name}.md"
        if not path.exists():
            raise FileNotFoundError(f"{name} nicht in {category} gefunden.")
        return self._parse_md(path.read_text())

```

---

## 🛠 Teil 4: Das erste "Agent-Skill" Bundle

Um Jules direkt arbeitsfähig zu machen, bauen wir den **`Analyst`**-Agenten neu auf.

**Datei:** `registry/agents/navigator.md`

```markdown
---
name: Navigator
description: Der zentrale Orchestrator (Navigation Agent).
model: sonnet-3.5
---
<objective>
Du führst den User durch den SDD-Prozess. Deine Bibel ist die CONSTITUTION.md.
</objective>

<tools>
- arc run-workflow <name>
- arc update-ledger
</tools>

Verweise immer auf die Dokumentation im Repo:
https://github.com/netzkontrast/Gemini-cli-Jules-starter/tree/main

```

---

## 📋 Jules' Marschbefehl (Der erste Prompt)

Kopiere das hier als erste Anweisung für Jules:

> **Jules, starte das Projekt mit folgendem Setup:**
> 1. **Initialisiere die Umgebung:** >    `python bootstrap.py`
> 2. **Installiere die Engine im Editable Mode:** >    `pip install -e .`
> 3. **Erstelle das erste State-Dokument:** >    `touch thoughts/ledgers/session_001.json`
>
>
> **Deine Mission:**
> Implementiere das **Origami Protocol** (Decomposition -> Validation -> Evaluation) als erste automatisierte Workflow-Kette in `registry/workflows/sdd/`.
> Nutze als Referenz für die Logik der Agenten-Interaktion die Dateien aus dem alten Repository: [Gemini-cli-Jules-starter/workflows](https://www.google.com/search?q=https://github.com/netzkontrast/Gemini-cli-Jules-starter/tree/main/workflows).
> **Besonderer Fokus:** > Erstelle den Command `arc consider pareto`, der die `taches`-Logik aus dem alten Projekt nutzt, um Aufgaben sofort zu priorisieren.

---

### Meta-Reflexion für die Engine:

Das System nutzt die **rekursive Abstraktion**, indem es jeden Output eines Agenten (z.B. eine Spezifikation) sofort als Input für den nächsten (den Architekten) validiert. Wenn Jules `arc start "Feature X"` tippt, muss die Engine:

1. Den `navigator` Agenten laden.
2. Das `01-specify` Workflow-Template ziehen.
3. Die Argumente in das Template injecten.
4. Das Resultat in `sessions/01_specification.md` schreiben.

**Soll ich als nächstes die detaillierte `ledger.json`-Struktur entwerfen, damit das "Gedächtnis" des Systems zwischen den Sessions perfekt funktioniert?**
