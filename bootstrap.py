import os
from pathlib import Path

def ignite_zero():
    # Structural Invariants
    dirs = [
        "src",                  # Logic Layer
        ".context",             # Persistent Memory (The Beads)
        "sessions",             # Active Execution Window
        "thoughts/ledgers",     # Decision History
        "thoughts/handoffs"     # Context Folding
    ]

    for d in dirs:
        Path(d).mkdir(parents=True, exist_ok=True)
        print(f"CREATED: {d}")

    # Initialize Minimal State
    state_file = Path(".context/mission_state.json")
    if not state_file.exists():
        state_file.write_text('{"current_mission": "Environment Setup", "status": "In-Progress", "mission_stack": [], "completed_beads": []}')
        print("INITIALIZED: .context/mission_state.json")

    # The Seed Prompt (The Constitution)
    constitution = Path(".context/CONSTITUTION.md")
    if not constitution.exists():
        constitution.write_text("# 📜 Gemini-Zero Constitution\n\n1. **Truth in State:** Validated via .context.\n2. **Context Economy:** Auto-handoff at 40% saturation.\n3. **One Mission:** Parallel tasks are forbidden.")
        print("ESTABLISHED: .context/CONSTITUTION.md")

if __name__ == "__main__":
    ignite_zero()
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
