# Workspace Architecture for AI Agents

> How to move from isolated chats to governing 50+ projects across desktop, laptop, and a 24/7 home node: word-capped shared memory, a zero-dependency coordinator dashboard, and a GDPR-shielded 3-2-1 backup setup.

## Why this architecture—and how it complements "Expanded Memory"

Juan José de Haro's Expanded Memory ecosystem solved a fundamental problem: preventing agent amnesia on a computer by sharing profile, notes, and wiki across tools like Antigravity, Claude Code, or Codex.

When volume grows to dozens of real-world projects—in my case, +50 active projects spanning educational web apps, classroom games, home automation, and personal utilities built with Antigravity (AGY CLI)—three new challenges emerge: status files ballooning to thousands of words, loss of global visibility across hundreds of pending tasks, and the critical risk of syncing machines without ever exposing school data (GDPR) or private keys on GitHub.

This guide documents a modular, production-tested architecture, refined with the Telegram teaching communities ChatGPT-IA-edu and Vibe Coding Educativo, and tool-agnostic: you can apply it with AGY CLI, Claude Code, Codex, or Gemini CLI and adopt only the level you actually need.

> **Not from a technical background? Start with Level 1 (no scripts or server)** You don't need to set up a NAS, install rclone, or touch scripts to benefit from this. If you only want your agent to stop losing the thread of a course or a handful of classroom apps, start with Level 1 (just 3 Markdown text files). You can check which level suits you in 1 minute with the 7-question self-assessment quiz.

## Get started with your agent in 1 click

### 1. Audit my system — Read-only audit prompt (recommended starting point)

```text
Read the published architecture at https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md.
Audit my current workspace IN READ-ONLY MODE (do not create or modify any files):
1) Count how many projects I have and the size (in words) of my status and instruction files.
2) Check whether I have sensitive files (.env, .xlsx, .csv, .db) exposed without .gitignore_global.
3) Honestly assess which of the 4 modular levels makes sense for me (Level 1, 2, 3, or 4) and which parts I do NOT need.
```

### 2. Deploy the Kit — Guided modular deployment prompt (v1.1.0)

```text
I want to deploy the AI Workspace Architecture tailored to my setup.
Download https://elcordones.github.io/arquitectura-workspace-ia/kit/arquitectura-workspace-ia-kit.zip, extract it to a temporary folder, read INSTALACIO_IA.md in full, and review the scripts before running anything.
Ask me which modular level I want to deploy and only ask for details you cannot infer from my machine.
```

### 3. Check version — Safe version check and update prompt

```text
Check https://elcordones.github.io/arquitectura-workspace-ia/VERSION.json and compare it against my local installation.
If a newer version exists, read novetats.md and ACTUALITZACIO_IA.md, summarize the changes for me, and ask for confirmation before updating scripts—keeping my profile, notes, and projects intact.
```

## Explore every part of the architecture

- **01 · MEMORY · [Bounded memory & shared notes](memoria.md)**: The 350 / 400 / 2,000-word rule, lossless rotation to HISTORIC_SESSIONS.md, and why having 50 projects does not multiply context usage.
- **02 · GOVERNANCE · [Workspace Coordinator (+ Demo)](coordinador.md)**: A single zero-dependency Python script generates JSON, Markdown, and an HTML Dashboard with Git status, audits, and a 1-click CLI prompt.
- **03 · SECURITY · [3-2-1 sync & GDPR shielding](sincronitzacio.md)**: Private GitHub + rclone dual channel, .gitignore_global, 24/7 node options (Synology/QNAP NAS, Mini-PC, Raspberry Pi), and Btrfs/ZFS snapshots.
- **04 · DECISION · [Interactive self-assessment & Prompts](diagnostic.md)**: 7-question quiz to decide between partial or full adoption + tailored prompt generator for any desktop agent.

## Quick glossary for teachers and non-technical users

Plain-language definitions of the technical terms used throughout this guide:

- **Desktop / CLI agent**: An AI assistant (such as AGY CLI, Claude Code, Codex, or Gemini CLI) that works directly inside the folders on your computer, not just in a web chat.
- **Git and repository**: A system that stores the change history of code and text files, allowing you to sync them across computers and roll back if needed.
- **.gitignore_global**: A global rules file that automatically prevents Git from ever uploading sensitive files (.env, student spreadsheets, keys) to GitHub.
- **rclone**: A free command-line tool for selectively copying private files to your cloud storage (Google Drive, Nextcloud, S3) separately from your code.
- **Slug and projects-map.json**: A simplified name without accents or spaces that GitHub uses for a URL; projects-map.json maps that name back to your real folder name.
- **24/7 Node / NAS**: A small home server kept running all day (Synology/QNAP NAS, Mini-PC, or Raspberry Pi) that automatically maintains a synced copy.
- **Snapshots (Btrfs / ZFS)**: Immutable disk snapshots that let you restore files from hours or days ago in seconds in case of accidental deletion or ransomware.
- **OAuth Client ID**: Your own free identifier created in Google Cloud so rclone connects to your Google Drive without relying on a shared key.
