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
