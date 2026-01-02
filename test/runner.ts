
import { exec } from "child_process";
import { promisify } from "util";

const execAsync = promisify(exec);

async function runTests() {
  console.log("Running environment checks...");
  try {
    // 1. Check if TypeScript compiles
    await execAsync("npm run build");
    console.log("✅ TypeScript compilation passed.");

    // 2. Check if Python ARC tool is installed and runnable
    const { stdout } = await execAsync("arc --help");
    if (stdout.includes("A.R.C. Cognitive OS CLI")) {
      console.log("✅ ARC CLI is installed and runnable.");
    } else {
      throw new Error("ARC CLI not working as expected.");
    }

    console.log("All environment verification tests passed.");
  } catch (error) {
    console.error("❌ Tests failed:", error);
    process.exit(1);
  }
}

runTests();
