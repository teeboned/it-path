---
name: obsidian-session-notes
description: Manage session notes in Obsidian. Use to start new session files, append tagged notes during a session, and summarize sessions at the end.
---

# Obsidian Session Notes

This skill automates the creation and management of session-based notes in an Obsidian vault located at `/mnt/c/Users/timbo/Documents/Obsidian/Notes`.

## Workflows

### 1. Start a New Session
When the user wants to start a learning session or "set things up", initialize a new note.
- **Action**: Run `node scripts/manage_note.cjs start`
- **Result**: Creates `Session YYYY-MM-DD.md` with initial frontmatter if it doesn't exist.

### 2. Append a Tagged Note
When the user mentions something important or asks to "note this", append it to the current session file.
- **Action**: Run `node scripts/manage_note.cjs append "<content>" "<tag>"`
- **Example**: "Add a note that we finished the skill creator" -> `node scripts/manage_note.cjs append "Finished the skill creator setup" "milestone"`

### 3. End and Summarize Session
When the user is ready to finish or "wrap up", summarize the entire note.
- **Workflow**:
    1. Read the current session file (`Session YYYY-MM-DD.md`).
    2. Generate a concise summary and a descriptive title based on the content.
    3. Update the frontmatter with the summary and set `status: completed`.
    4. Optionally rename the file to include the descriptive title for better searchability.

## Configuration
- **Vault Path**: `/mnt/c/Users/timbo/Documents/Obsidian/Notes`
- **File Pattern**: `Session YYYY-MM-DD.md`
- **Default Tags**: `#session`
