import * as fs from 'fs/promises';
import * as path from 'path';

const MISSION_STATE_PATH = '.context/mission_state.json';

interface MissionState {
    current_mission: string;
    status: string;
    mission_stack: string[];
    completed_beads: string[];
}

export class Loom {
    async getState(): Promise<MissionState> {
        try {
            const content = await fs.readFile(MISSION_STATE_PATH, 'utf-8');
            return JSON.parse(content);
        } catch (error) {
            // Initialize if not exists
            const initialState: MissionState = {
                current_mission: "No Active Mission",
                status: "Idle",
                mission_stack: [],
                completed_beads: []
            };
            await this.saveState(initialState);
            return initialState;
        }
    }

    async saveState(state: MissionState): Promise<void> {
        const dir = path.dirname(MISSION_STATE_PATH);
        await fs.mkdir(dir, { recursive: true });
        await fs.writeFile(MISSION_STATE_PATH, JSON.stringify(state, null, 2));
    }

    async pushMission(mission: string): Promise<void> {
        const state = await this.getState();
        if (state.current_mission && state.current_mission !== "No Active Mission") {
            state.mission_stack.push(state.current_mission);
        }
        state.current_mission = mission;
        state.status = "In-Progress";
        await this.saveState(state);
        console.log(`[Loom] Mission pushed: ${mission}`);
    }

    async popMission(): Promise<string> {
        const state = await this.getState();
        const finishedMission = state.current_mission;

        if (state.mission_stack.length > 0) {
            state.current_mission = state.mission_stack.pop()!;
        } else {
            state.current_mission = "No Active Mission";
            state.status = "Idle";
        }

        if (finishedMission && finishedMission !== "No Active Mission") {
            state.completed_beads.push(finishedMission);
        }

        await this.saveState(state);
        console.log(`[Loom] Mission completed: ${finishedMission}`);

        // Reflective Hook
        const reflectionPrompt = "\n[REFLECTIVE HOOK] Did your current persona (objective/tools) help or hinder this task? Suggest one improvement for agents.md.";
        console.log(reflectionPrompt);
        return reflectionPrompt;
    }
}
