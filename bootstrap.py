import os
import sys
import subprocess

DIRECTORIES = [
    "src/arc_core",
    "registry/agents",
    "registry/templates",
    "sessions",
    "thoughts",
    "specs",
]

CONSTITUTION_CONTENT = """# A.R.C. CONSTITUTION

## 1. Governance Layer
Defines the cognitive limits and rules of the system.

### Principles

#### 1.1 Context Economy
- **Automatic Handoff**: The system must initiate a "folding" (handoff) process when context usage reaches 40% of the limit.
- **Recursive Abstraction**: Information must be summarized and folded. Detailed context is cleared after summarization, retaining only "Fact-Tokens" in the Ledger.

#### 1.2 Truth in Ledger
- **Single Source of Truth**: The Ledger (Memory Layer) holds the synchronized state of all agents.
- **Documentation**: All decisions and architectural facts must be documented in the Ledger.
- **Verification**: No code implementation without prior test specification.

## 2. Execution Layer (The Engine)
- The Engine processes Markdown files as programs.
- It parses XML-based instructions.

## 3. Memory Layer (The Ledger)
- JSON/YAML-based persistent memory.
"""

REQUIRED_PACKAGES = [
    "click",
    "pyyaml",
    "jinja2"
]

def create_directories():
    print("Creating directory structure...")
    for directory in DIRECTORIES:
        os.makedirs(directory, exist_ok=True)
        print(f"  [OK] {directory}")

def create_constitution():
    filepath = "specs/CONSTITUTION.md"
    if not os.path.exists(filepath):
        print(f"Creating {filepath}...")
        with open(filepath, "w") as f:
            f.write(CONSTITUTION_CONTENT)
        print(f"  [OK] {filepath}")
    else:
        print(f"  [SKIP] {filepath} already exists.")

def check_dependencies():
    print("Checking dependencies...")
    missing = []
    for package in REQUIRED_PACKAGES:
        try:
            __import__(package)
            print(f"  [OK] {package}")
        except ImportError:
            missing.append(package)
            print(f"  [MISSING] {package}")

    if missing:
        print(f"Please install missing packages: pip install {' '.join(missing)}")
        sys.exit(1)

def main():
    print("Bootstrapping A.R.C. Operating System...")
    create_directories()
    create_constitution()
    # creating empty __init__.py files
    open("src/__init__.py", "a").close()
    open("src/arc_core/__init__.py", "a").close()

    print("\nBootstrap complete. Environment is ready.")

if __name__ == "__main__":
    main()
