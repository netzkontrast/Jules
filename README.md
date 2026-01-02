# Gemini-Zero Environment

**Philosophy:** "Code is Context. Context is Liquid."

## Overview
Gemini-Zero is a recursive, autopoietic development environment designed for agentic workflows. It implements the "Origami Protocol," starting as a minimal seed and "folding" into a complex toolset as needed.

## Setup

1.  **Initialize**:
    ```bash
    npm install
    cp .env.template .env
    # Fill in your API keys in .env
    ```

2.  **Ignition**:
    ```bash
    npm start
    ```
    The kernel will boot and ask for a "Prime Directive" if no mission is active.

## Core Concepts

*   **Agent-Kernel (AK)**: `src/kernel.ts` - The minimal interface for file system I/O and tool execution.
*   **AB Method**: Task management via `.context/mission_state.json`. Focus on one "Bead" (task) at a time.
*   **Context7**: Real-time documentation retrieval via MCP (Model Context Protocol).
*   **Repomix**: Context compression for the LLM.

## Usage

*   **Missions**: The agent works on one mission at a time.
*   **Context**: Use `.context/knowledge_graph.md` to store learned patterns.
*   **Tools**: The agent uses `read_file`, `write_file`, and `exec_command` to interact with the environment.
*   **Skills**: Managed via `openskills`. See [docs/OPENSKILLS.md](docs/OPENSKILLS.md) for usage.

## "Origami" Workflow

1.  **Initialization**: Run `npm start`.
2.  **Inflation**: Provide a directive.
3.  **Folding**: The agent constructs necessary tools and code.
4.  **Refactoring**: Clean up context after each mission.
