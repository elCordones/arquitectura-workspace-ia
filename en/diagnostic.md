# Interactive Self-Assessment & Prompt Catalog

> Not everyone needs a NAS or 50 repositories. Answer 7 quick questions for an honest assessment of what fits—and what you can skip—or grab the audit prompts directly for your agent.

## Self-assessment questionnaire (7 questions)

Answer based on your current setup. Everything runs 100% in your browser (zero data sent) and generates an honest modular recommendation + a tailored prompt for your agent.

- **1. How many active projects or folders do you typically maintain?**: 1 to 5 projects / 6 to 15 projects / More than 15 projects (large ecosystem)
- **2. How many machines do you use with AI agents?**: 1 computer only / 2 machines (e.g., desktop + laptop) / Multiple machines and I want automatic 24/7 backups
- **3. What kind of sensitive data lives inside your folders?**: Only code or text with no private data / API keys, .env files, or MCP configurations / Personal or student data (GDPR: .xlsx, .csv, .db)
- **4. Which AI tool do you primarily use?**: Terminal agent (AGY CLI, Claude Code, Codex, Gemini CLI) / AI editor (Cursor, Windsurf, VS Code + agent) / Mostly web chat (but I want to move to a local agent)
- **5. How do you currently manage memory across sessions?**: I start from scratch or re-explain the context every time / I have a global instructions file, but no per-project structure / I already keep status docs, but they grow unbounded and bloat
- **6. What is your main bottleneck right now?**: Losing track of a project from one week to the next / Not knowing at a glance what is pending or modified in Git / Fear of machines falling out of sync or leaking private data to GitHub
- **7. Do you have any always-on 24/7 hardware for automated backups?**: No extra server (just PC/laptop and cloud) / Linux Mini-PC or Raspberry Pi with SSD / Home NAS (Synology, QNAP, TrueNAS, or similar)

## Catalog of 4 standard prompts for your desktop agent

### Prompt 1 · Diagnostic audit of your setup (Read-only)

```text
Audit my current workspace IN READ-ONLY MODE (do not create or modify any files) using https://elcordones.github.io/arquitectura-workspace-ia/LLMS.md as a reference.
Analyze and present a short table showing:
1. Number of project folders and which ones have a status doc or README.
2. Word counts for my global instruction files and project status docs (flag any over 2,000 words).
3. Privacy risks: detect whether .env, .xlsx, .csv, or .db files exist inside folders with .git and check if core.excludesfile is configured.
4. An honest recommendation of which AI Workspace Architecture Level (1, 2, 3, or 4) delivers the most value for me right now.
```

### Prompt 2 · Lossless compaction of a bloated PROJECT_STATUS.md (> 2,000 words)

```text
Audit this project's PROJECT_STATUS.md file and count how many words it has.
If it exceeds 2,000 words, apply a LOSSLESS rotation (zero information loss):
1. Move all previous session logs (except the latest) and old completed task lists [x] to HISTORIC_SESSIONS.md (or docs/HISTORIC_SESSIONS.md).
2. Keep in PROJECT_STATUS.md only: Current specifications, Overall status, Latest session, Exact checkpoint where we stopped, a link to HISTORIC_SESSIONS.md, and Pending tasks [ ] (removing verbatim duplicates if any).
3. Verify with a word count that PROJECT_STATUS.md is under 2,000 words before finishing.
```

### Prompt 3 · GDPR & secrets shielding audit before syncing

```text
Run a security audit on this workspace before setting up any Git sync:
1. Check whether git config --global core.excludesfile points to a valid .gitignore_global.
2. Compare its rules against https://elcordones.github.io/arquitectura-workspace-ia/kit/gitignore_global.txt.
3. Search all local repositories for any .env, .xlsx, .csv, .db, .sqlite, or mcp_config.json files tracked by Git (`git ls-files`).
4. If you find risks, propose a step-by-step remediation plan without pushing or deleting anything automatically.
```

### Prompt 4 · Deploy the Coordinator (scan_projects.py) in my workspace

```text
Download https://elcordones.github.io/arquitectura-workspace-ia/kit/scan_projects.py, review the source code with me to confirm it has no external dependencies or unexpected paths, save it to my workspace scripts folder, and run it locally to generate WORKSPACE_INDEX.json, WORKSPACE_DASHBOARD.md, and WORKSPACE_DASHBOARD.html.
When done, summarize the warnings detected in the Audit tab.
```

