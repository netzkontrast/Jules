import * as fs from 'fs/promises';
import * as path from 'path';
import * as readline from 'readline';
import { exec } from 'child_process';
import { promisify } from 'util';
import * as dotenv from 'dotenv';
import { z } from 'zod';
import { Client } from '@modelcontextprotocol/sdk/client/index.js';
import { StdioClientTransport } from '@modelcontextprotocol/sdk/client/stdio.js';

dotenv.config();

const execAsync = promisify(exec);

// --- Types ---

interface MissionState {
  current_mission: string | null;
  mission_stack: string[];
  completed_beads: string[];
}

// --- Constants ---

const ROOT_DIR = process.cwd();
const CONTEXT_DIR = path.join(ROOT_DIR, '.context');
const MISSION_STATE_FILE = path.join(CONTEXT_DIR, 'mission_state.json');

// --- Kernel Implementation ---

export class Kernel {
  private rl: readline.Interface;
  private mcpClient: Client | null = null;

  constructor() {
    this.rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout,
    });
  }

  // --- MCP Setup ---

  /**
   * Initializes the MCP Client connection.
   * Currently configured to connect to a local command (e.g. npx context7-server)
   * or a dummy transport if not configured.
   */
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

  // --- Core Tools ---

  /**
   * Reads a file from the filesystem.
   */
  async read_file(filepath: string): Promise<string> {
    try {
      const fullPath = path.resolve(ROOT_DIR, filepath);
      const content = await fs.readFile(fullPath, 'utf-8');
      return content;
    } catch (error: any) {
      throw new Error(`Failed to read file ${filepath}: ${error.message}`);
    }
  }

  /**
   * Writes content to a file.
   */
  async write_file(filepath: string, content: string): Promise<void> {
    try {
      const fullPath = path.resolve(ROOT_DIR, filepath);
      const dir = path.dirname(fullPath);
      await fs.mkdir(dir, { recursive: true });
      await fs.writeFile(fullPath, content, 'utf-8');
      console.log(`[Kernel] Wrote to ${filepath}`);
    } catch (error: any) {
      throw new Error(`Failed to write file ${filepath}: ${error.message}`);
    }
  }

  /**
   * Executes a shell command with user confirmation for potentially destructive actions.
   */
  async exec_command(command: string): Promise<string> {
    // Basic sandboxing/safety check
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
      return stdout;
    } catch (error: any) {
      throw new Error(`Command failed: ${error.message}`);
    }
  }

  /**
   * Fetches documentation via Context7 (MCP).
   */
  async fetch_docs(query: string): Promise<string> {
    if (!this.mcpClient) {
        return `[Kernel] MCP Client not connected. Cannot fetch docs for "${query}". Set MCP_SERVER_COMMAND in .env.`;
    }

    console.log(`[Kernel] Fetching docs for: ${query} via Context7...`);
    try {
        // Assuming Context7 exposes a tool or resource.
        // This uses a generic 'callTool' pattern, assuming a tool named 'search_docs' or similar.
        // Adjust based on actual Context7 spec.
        const result = await this.mcpClient.callTool({
            name: "search_docs", // Hypothetical tool name
            arguments: { query }
        });
        return JSON.stringify(result);
    } catch (e: any) {
        return `[Kernel] MCP Call Failed: ${e.message}`;
    }
  }

  // --- Helper Methods ---

  private ask_user_confirmation(question: string): Promise<boolean> {
    return new Promise((resolve) => {
      this.rl.question(`${question} `, (answer) => {
        resolve(answer.toLowerCase() === 'y' || answer.toLowerCase() === 'yes');
      });
    });
  }

  private ask_user_input(prompt: string): Promise<string> {
    return new Promise((resolve) => {
      this.rl.question(`${prompt} `, (answer) => {
        resolve(answer.trim());
      });
    });
  }

  async load_mission_state(): Promise<MissionState> {
    try {
      const content = await this.read_file('.context/mission_state.json');
      return JSON.parse(content) as MissionState;
    } catch (error) {
      return {
        current_mission: null,
        mission_stack: [],
        completed_beads: [],
      };
    }
  }

  async save_mission_state(state: MissionState): Promise<void> {
    await this.write_file('.context/mission_state.json', JSON.stringify(state, null, 2));
  }

  // --- Boot Sequence ---

  async boot() {
    console.log('--- SYSTEM INITIALIZATION: GEMINI-ZERO PROTOCOL ---');

    // Init MCP
    await this.init_mcp();

    let state = await this.load_mission_state();

    if (!state.current_mission) {
      console.log('[Kernel] No active mission found.');
      const directive = await this.ask_user_input('ENTER PRIME DIRECTIVE (Initial Mission):');

      if (directive) {
        state.current_mission = directive;
        await this.save_mission_state(state);
        console.log(`[Kernel] Mission set: ${directive}`);
      } else {
        console.log('[Kernel] No directive received. Standing by.');
      }
    } else {
      console.log(`[Kernel] Resuming Mission: ${state.current_mission}`);
    }

    console.log('[Kernel] Environment ready. Starting REPL...');
    await this.repl();
  }

  async repl() {
    const help = `
Available Commands:
  /read <path>        - Read a file
  /write <path> <txt> - Write to a file
  /exec <cmd>         - Execute shell command
  /docs <query>       - Fetch docs via MCP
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

            if (trimmed.startsWith('/read ')) {
                const path = trimmed.substring(6).trim();
                try {
                    const content = await this.read_file(path);
                    console.log(content);
                } catch(e: any) { console.error(e.message); }
            } else if (trimmed.startsWith('/write ')) {
                // simple parsing
                const firstSpace = trimmed.indexOf(' ', 7);
                if (firstSpace === -1) {
                    console.error("Usage: /write <path> <content>");
                } else {
                    const path = trimmed.substring(7, firstSpace).trim();
                    const content = trimmed.substring(firstSpace + 1);
                    try {
                        await this.write_file(path, content);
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
                const res = await this.fetch_docs(query);
                console.log(res);
            } else {
                console.log("Unknown command. " + help);
            }

            ask();
        });
    };
    ask();
  }
}

// --- Entry Point ---

if (require.main === module) {
  const kernel = new Kernel();
  kernel.boot().catch(err => {
    console.error('[Kernel] Fatal Error:', err);
    process.exit(1);
  });
}
