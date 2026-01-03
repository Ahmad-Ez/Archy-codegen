# Archy Agent Integration Protocol

This document describes how to use Archy in "Headless Mode," allowing AI agents or scripts to drive the development process programmatically without manual clipboard interaction.

## Headless Mode Basics

In headless mode, you run `archy.py` with the project path and a single command. Archy executes the command and exits.

**Syntax:**
```bash
python archy.py <project_path> <command> [args...]
```

**Example:**
```bash
# Run the 'check' command on the current directory
python archy.py . check
```

## The "Prompt-Update" Loop

To drive Archy with an LLM, you use two special commands: `get-prompt` and `apply`.

### 1. `get-prompt <command> <args>`

Generates the context-aware prompt that *would* have been copied to the clipboard, but prints it to `stdout` instead.

**Usage:**
```bash
python archy.py . get-prompt plan "A simple CLI for counting words"
python archy.py . get-prompt code M1-T1
```

**Output:**
The command will output the full prompt text. An agent should capture this output and feed it to the LLM.

### 2. `apply <path/to/response.json>`

Takes a JSON file containing the LLM's response and applies the state update to the project.

**Usage:**
```bash
python archy.py . apply response.json
```

**Stdin Support:**
You can pass `-` as the file path to pipe JSON directly from stdin.
```bash
cat response.json | python archy.py . apply -
```

**JSON Structure:**
The JSON must follow the standard Archy output schema:
```json
{
  "status": "success",
  "message": "Description of changes...",
  "stateUpdate": {
    "plan": { ... },
    "specifications": { ... },
    "code": { ... }
  }
}
```

## Recommended Workflow for Agents

1.  **Initialize**:
    *   Create a directory.
    *   Create an `.archy/archetype.conf` file containing the name of the archetype (e.g., `simple` or `generic_webapp`).
    *   Run `python archy.py . check` to verify.

2.  **Plan**:
    *   `python archy.py . get-prompt plan "Project description..."`
    *   Agent calls LLM with the prompt.
    *   Agent saves LLM response to `response.json`.
    *   `python archy.py . apply response.json`

3.  **Specify**:
    *   Parse the `project_state.json` (or use `show-plan`) to find Milestone IDs.
    *   Loop through Milestones:
        *   `python archy.py . get-prompt specify M1`
        *   Call LLM -> `apply response.json`

4.  **Code**:
    *   Parse state to find Task IDs.
    *   Loop through Tasks:
        *   `python archy.py . get-prompt code M1-T1`
        *   Call LLM -> `apply response.json`

5.  **Sync**:
    *   `python archy.py . sync all` (Note: This may prompt for confirmation unless you modify `archy.py` or use `yes | python ...` if interactive prompts persist. In pure headless logic, sync might need a flag to force-save).
