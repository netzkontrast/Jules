import os
import pathlib

DIRECTORIES = [
    "src/arc_core",
    "registry/agents",
    "thoughts",
    "specs",
    "sessions"
]

FILES = {
    "src/arc_core/__init__.py": "",
    "registry/__init__.py": "",
    "requirements.txt": "click\npyyaml\njinja2\n",
    "AGENTS.md": """# AGENTS.md

## Scope
This file applies to the entire `Project A.R.C.` repository.

## Instructions
* **Context Economy:** Always check the current context size. If it approaches 40%, propose a summarization (Handoff).
* **Ledger Truth:** All architectural decisions and state changes MUST be recorded in `thoughts/`.
* **Code Style:** Python code must be typed (type hints) and documented.
"""
}

def bootstrap():
    print("Bootstrapping Project A.R.C. ...")

    # Create Directories
    for d in DIRECTORIES:
        path = pathlib.Path(d)
        path.mkdir(parents=True, exist_ok=True)
        print(f"Created directory: {d}")

    # Create Files
    for file_path, content in FILES.items():
        path = pathlib.Path(file_path)
        if not path.exists():
            with open(path, "w") as f:
                f.write(content)
            print(f"Created file: {file_path}")
        else:
            print(f"File exists (skipped): {file_path}")

    print("Bootstrap complete.")

if __name__ == "__main__":
    bootstrap()
