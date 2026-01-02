# A.R.C. CONSTITUTION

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
