/**
 * GEMINI-ZERO KERNEL v0.1
 * Purpose: Secure File I/O and Documentation Retrieval Bridge.
 */
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";
import * as fs from "fs/promises";
import * as path from 'path';
import { exec } from "child_process";
import { promisify } from "util";
import * as readline from 'readline';
import * as dotenv from 'dotenv';
import { Loom } from "./utils/loom.js";

dotenv.config();

const execAsync = promisify(exec);
const EXIT_FOLD = 42;

export class ZeroKernel {
    private rl: readline.Interface;
    private mcpClient: Client | null = null;
    private session_history: Set<string> = new Set();
    private estimated_tokens: number = 0;
    private loom: Loom;

    constructor() {
        this.rl = readline.createInterface({
            input: process.stdin,
            output: process.stdout,
        });
        this.loom = new Loom();
    }

    // --- MCP Setup ---
    async init_mcp() {
        const mcpCommand = process.env.MCP_SERVER_COMMAND;
        if (mcpCommand) {
            console.log(`[Kernel] Connecting to MCP Server: ${mcpCommand}...`);
            const [cmd, ...args] = mcpCommand.split(' ');
            const transport = new StdioClientTransport({
                command: cmd,
                args: args
            });

            this.mcpClient = new Client({
                name: "gemini-zero-kernel",
                version: "0.1.0"
            }, {
                capabilities: {}
            });

            try {
                await this.mcpClient.connect(transport);
                console.log('[Kernel] MCP Connected.');
            } catch (e: any) {
                 console.error(`[Kernel] Failed to connect to MCP: ${e.message}`);
                 this.mcpClient = null;
            }
        } else {
            console.log('[Kernel] No MCP_SERVER_COMMAND configured. Context7 features disabled.');
        }
    }

    // Sensory Organ: Read File
    async observe(filepath: string): Promise<string> {
        const content = await fs.readFile(filepath, "utf-8");
        this.session_history.add(filepath);
        this.monitorContext(content.length);
        return content;
    }

    // Auditor: The Reflective Mirror
    auditorReview(filepath: string, content: string): boolean {
        // 1. Constitutional Check: God Object
        const lines = content.split('\n').length;
        if (lines > 300) { // Arbitrary limit for "God Object"
             console.log(`[Auditor] REJECTED: ${filepath} is too large (${lines} lines). Breaks 'God Object' constraint.`);
             return false;
        }

        // 2. Constitutional Check: Skipping Tests
        if (content.includes('// @skip-tests') || content.includes('// NO_TESTS')) {
             console.log(`[Auditor] REJECTED: ${filepath} attempts to bypass testing. Violation of Constitution.`);
             return false;
        }

        console.log(`[Auditor] APPROVED: ${filepath}`);
        return true;
    }

    // Actuator: Write File
    async manifest(filepath: string, content: string): Promise<void> {
        if (!this.auditorReview(filepath, content)) {
            throw new Error(`Auditor Rejected Change for ${filepath}`);
        }

        const dir = path.dirname(filepath);
        await fs.mkdir(dir, { recursive: true });
        await fs.writeFile(filepath, content);
        this.monitorContext(content.length);
        console.log(`MANIFESTED: ${filepath}`);
    }

    // Monitor Context Usage
    monitorContext(chars: number) {
        // Rough estimate: 4 chars = 1 token
        const tokens = Math.ceil(chars / 4);
        this.estimated_tokens += tokens;
        // In a real system, we might warn if > 40%, but here we just track it.
    }

    // Sensory Organ: Context7 Integration (via MCP)
    async fetchDocs(query: string) {
        if (!this.mcpClient) {
            console.log(`[Kernel] MCP Client not connected. Cannot fetch docs for "${query}".`);
            return;
        }

        console.log(`QUERYING CONTEXT7: ${query}`);
        try {
            const result: any = await this.mcpClient.callTool({
                name: "search_docs",
                arguments: { query }
            });
            const resStr = JSON.stringify(result);
            this.monitorContext(resStr.length);
            return resStr;
        } catch (e: any) {
            console.log(`[Kernel] MCP Call Failed: ${e.message}`);
        }
    }

    // Folding: Recursive Abstraction (The Handoff)
    async fold() {
        console.log("Beginning Session-Fold Protocol...");

        // 1. Identify Vital Few (Pareto Principle)
        // Just take the last 2 unique files for now, or all if less than 2.
        const files = Array.from(this.session_history);
        const vital_few = files.slice(-2);

        // 2. Load Template
        let template = "";
        try {
             template = await fs.readFile("registry/templates/handoff.md.j2", "utf-8");
        } catch (e) {
            console.error("Template not found, using fallback.");
            template = "# Session Handoff\n\nVital Few:\n{% for file in vital_few %}- {{ file }}\n{% endfor %}";
        }

        // 3. Prompt for Summary (Simulated for automation if non-interactive, or could use an LLM here)
        // For M-003, we will simulate the LLM generation or ask the user.
        // Since the prompt asks to "Prompts the LLM: Current context is at 40%...",
        // we will print that.
        console.log("Current context is at 40%. Generate a High-Density Handoff Artifact based on the Pareto Principle.");

        // In a real agent loop, the agent would respond. Here, we'll use a placeholder or ask input.
        // If we are in non-interactive mode (e.g. piped input), we can't easily ask.
        // We'll assume the "Agent" (user) provides the sections.
        // For the purpose of the "Experiment", we will mock the content if it's not provided.

        const goal_horizon = "Continue mission execution.";
        const invariant_state = "Filesystem updated.";
        const dead_ends = "None.";
        const timestamp = new Date().toISOString().replace(/:/g, "-");

        // 4. Fill Template
        let content = template
            .replace("{{ timestamp }}", timestamp)
            .replace("{{ goal_horizon }}", goal_horizon)
            .replace("{{ invariant_state }}", invariant_state)
            .replace("{{ dead_ends }}", dead_ends);

        // Handle the loop for vital_few manually since we don't have Jinja
        // Regex to find the block: {% for file in vital_few %}(...){% endfor %}
        const loopRegex = /{% for file in vital_few %}([\s\S]*?){% endfor %}/;
        const match = content.match(loopRegex);
        if (match) {
            const loopBody = match[1];
            const loopContent = vital_few.map(f => loopBody.replace("{{ file }}", f)).join("");
            content = content.replace(loopRegex, loopContent);
        }

        const filename = `fold_${timestamp}.md`;
        const filepath = path.join("thoughts/handoffs", filename);

        // 5. Write Output
        await this.manifest(filepath, content);

        // 6. Update Mission State
        const statePath = ".context/mission_state.json";
        try {
            const stateRaw = await fs.readFile(statePath, "utf-8");
            const state = JSON.parse(stateRaw);
            state.last_fold_id = filename;
            state.current_context_usage = 0; // Reset
            await fs.writeFile(statePath, JSON.stringify(state, null, 2));
        } catch (e) {
            console.error("Failed to update mission state:", e);
        }

        console.log(`[Kernel] Session Folded. Artifact: ${filepath}`);
        console.log(`[Kernel] Exiting with code ${EXIT_FOLD}...`);
        process.exit(EXIT_FOLD);
    }

    // --- Legacy / Compatibility Methods for CLI ---

    async exec_command(command: string): Promise<string> {
        const destructiveKeywords = ['rm ', 'mv ', 'chmod ', 'chown ', 'sudo '];
        const isDestructive = destructiveKeywords.some(kw => command.includes(kw));

        if (isDestructive) {
          const confirmed = await this.ask_user_confirmation(`Execute destructive command: "${command}"? (y/N)`);
          if (!confirmed) {
            throw new Error('Command execution aborted by user.');
          }
        }

        try {
          console.log(`[Kernel] Executing: ${command}`);
          const { stdout, stderr } = await execAsync(command);
          if (stderr) {
            console.warn(`[Kernel] stderr: ${stderr}`);
          }
          this.monitorContext((stdout || "").length + (stderr || "").length);
          return stdout;
        } catch (error: any) {
          throw new Error(`Command failed: ${error.message}`);
        }
    }

    private ask_user_confirmation(question: string): Promise<boolean> {
        return new Promise((resolve) => {
          this.rl.question(`${question} `, (answer) => {
            resolve(answer.toLowerCase() === 'y' || answer.toLowerCase() === 'yes');
          });
        });
    }

    async boot() {
        console.log('--- SYSTEM INITIALIZATION: GEMINI-ZERO PROTOCOL ---');
        await this.init_mcp();
        console.log('[Kernel] Environment ready. Starting REPL...');
        await this.repl();
    }

    async repl() {
        const help = `
    Available Commands:
      /observe <path>     - Read a file
      /manifest <path> <txt> - Write to a file
      /exec <cmd>         - Execute shell command
      /docs <query>       - Fetch docs via MCP
      /fold               - Fold context (Session Handoff)
      /fold <summary>     - Fold context
      /mission push <msg> - Push a new mission
      /mission pop        - Complete current mission
      /exit               - Exit kernel
        `;
        console.log(help);

        const ask = () => {
            this.rl.question('> ', async (line) => {
                const trimmed = line.trim();
                if (trimmed === '/exit') {
                    this.rl.close();
                    process.exit(0);
                }

                if (trimmed.startsWith('/mission push ')) {
                    const msg = trimmed.substring(14).trim();
                    try {
                        await this.loom.pushMission(msg);
                    } catch (e: any) { console.error(e.message); }
                } else if (trimmed === '/mission pop') {
                    try {
                        await this.loom.popMission();
                    } catch (e: any) { console.error(e.message); }
                } else if (trimmed.startsWith('/observe ')) {
                    const path = trimmed.substring(9).trim();
                    try {
                        const content = await this.observe(path);
                        console.log(content);
                    } catch(e: any) { console.error(e.message); }
                } else if (trimmed.startsWith('/manifest ')) {
                    const firstSpace = trimmed.indexOf(' ', 10);
                    if (firstSpace === -1) {
                        console.error("Usage: /manifest <path> <content>");
                    } else {
                        const path = trimmed.substring(10, firstSpace).trim();
                        const content = trimmed.substring(firstSpace + 1);
                        try {
                            await this.manifest(path, content);
                        } catch(e: any) { console.error(e.message); }
                    }
                } else if (trimmed.startsWith('/exec ')) {
                    const cmd = trimmed.substring(6).trim();
                    try {
                        const res = await this.exec_command(cmd);
                        console.log(res);
                    } catch(e: any) { console.error(e.message); }
                } else if (trimmed.startsWith('/docs ')) {
                    const query = trimmed.substring(6).trim();
                    const res = await this.fetchDocs(query);
                    console.log(res);
                } else if (trimmed.startsWith('/fold')) {
                    // Trigger fold
                    try {
                        await this.fold();
                    } catch(e: any) { console.error(e.message); }
                } else {
                    console.log("Unknown command. " + help);
                }

                ask();
            });
        };
        ask();
    }
}

if (require.main === module) {
    const kernel = new ZeroKernel();
    kernel.boot().catch(err => {
        console.error('[Kernel] Fatal Error:', err);
        process.exit(1);
    });
}
