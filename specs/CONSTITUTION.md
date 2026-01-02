# THE CONSTITUTION of Project A.R.C.

## 1. Governance Layer

This document is the highest authority in the A.R.C. (Agentic Recursive Context) ecosystem. All agents and execution engines must adhere to these principles.

### 1.1 The Prime Directive: Context Economy
The "Context Economy" is the core resource management principle.
* **The 40% Rule:** When the active context window usage reaches 40%, the system MUST initiate a "Handoff" or "Folding" sequence.
* **Recursive Abstraktion (The Origami Protocol):**
    1.  **Decompose:** Break tasks into atomic sub-tasks.
    2.  **Execute:** Solve the sub-task.
    3.  **Fold:** Summarize the result into a "Fact-Token" (high-density information).
    4.  **Recurse:** Pass ONLY the Fact-Token to the next iteration. Discard the raw execution logs.

### 1.2 The Source of Truth: The Ledger
* **Memory Layer:** The `thoughts/` directory is the physical manifestation of "The Ledger".
* **Immutability of Fact:** If it is not in the Ledger, it did not happen.
* **Synchronization:** All agents must read from and write to the Ledger to maintain state.

### 1.3 Architecture
1.  **Governance:** `specs/CONSTITUTION.md` (This document).
2.  **Execution:** `src/arc_core/` (The Engine).
3.  **Memory:** `thoughts/` (The Ledger).

## 2. Operational Rules

### 2.1 Agent Interaction
* Agents interact via **XML-structured** prompts.
* Agents do not communicate directly; they communicate via the Ledger and the Engine.

### 2.2 Code Integrity
* No code shall be committed without prior specification in the Ledger.
* Tests are not optional; they are the validation of the specification.
