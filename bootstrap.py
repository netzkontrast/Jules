import os
import sys
import subprocess

DIRECTORIES = [
    "src/arc_core",
    "registry/agents",
    "sessions",
    "thoughts",
    "specs",
]

CONSTITUTION_CONTENT = """# A.R.C. Constitution

## 1. Context Economy
- **Folding Protocol**: When context usage reaches 40%, the current context must be summarized into a "Fact-Token" and the raw context discarded.
- **Recursive Abstraction**: Information must be stored in the highest level of abstraction possible without losing semantic truth.

## 2. Truth in Ledger
- **Ledger Integrity**: The `thoughts/` directory (The Ledger) is the single source of truth.
- **Documentation**: Every decision and architectural change must be recorded in the Ledger.
- **Verification**: No code shall be committed without a corresponding specification and test plan.
"""

def create_directories():
    print("Creating directory structure...")
    for directory in DIRECTORIES:
        os.makedirs(directory, exist_ok=True)
        print(f"  - Created {directory}/")

def create_constitution():
    print("Creating Governance Layer...")
    constitution_path = "specs/CONSTITUTION.md"
    if not os.path.exists(constitution_path):
        with open(constitution_path, "w") as f:
            f.write(CONSTITUTION_CONTENT)
        print(f"  - Created {constitution_path}")
    else:
        print(f"  - {constitution_path} already exists")

def install_dependencies():
    print("Checking dependencies...")
    packages = ["click", "pyyaml", "jinja2"]
    for package in packages:
        try:
            __import__(package)
            print(f"  - {package} is already installed")
        except ImportError:
            print(f"  - Installing {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])

def main():
    print("Initializing A.R.C. Operating System...")
    create_directories()
    create_constitution()
    install_dependencies()

    # Create an empty __init__.py in src/arc_core to make it a package
    with open("src/arc_core/__init__.py", "w") as f:
        pass

    print("\nBootstrap complete. A.R.C. is ready.")

if __name__ == "__main__":
    main()
