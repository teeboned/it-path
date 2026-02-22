const fs = require('fs');
const path = require('path');

const VAULT_PATH = '/mnt/c/Users/timbo/Documents/Obsidian/Notes';

function getSessionFilePath() {
    const today = new Date().toISOString().split('T')[0];
    return path.join(VAULT_PATH, `Session ${today}.md`);
}

function startSession() {
    const filePath = getSessionFilePath();
    if (!fs.existsSync(filePath)) {
        const content = `---
date: ${new Date().toISOString()}
tags: [session]
status: active
---
# Session ${new Date().toLocaleDateString()}

`;
        fs.writeFileSync(filePath, content);
        console.log(`Started new session note: ${filePath}`);
    } else {
        console.log(`Session note already exists: ${filePath}`);
    }
}

function appendNote(content, tag) {
    const filePath = getSessionFilePath();
    if (!fs.existsSync(filePath)) {
        startSession();
    }
    const formattedNote = `
- [${new Date().toLocaleTimeString()}] #${tag || 'note'}: ${content}
`;
    fs.appendFileSync(filePath, formattedNote);
    console.log(`Appended note to: ${filePath}`);
}

const action = process.argv[2];
const arg1 = process.argv[3];
const arg2 = process.argv[4];

if (action === 'start') {
    startSession();
} else if (action === 'append') {
    appendNote(arg1, arg2);
} else {
    console.error('Usage: node manage_note.cjs [start|append] [content] [tag]');
    process.exit(1);
}
