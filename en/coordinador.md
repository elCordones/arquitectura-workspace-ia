# The Workspace Coordinator (scan_projects.py)

> When you manage dozens of folders, the bottleneck is no longer coding—it is knowing what is half-finished, what has unpushed Git changes, and which project needs documentation upkeep.

## Flat prefix taxonomy (why not deep subfolders)

Instead of creating deeply nested trees (Projects/Education/UpperPrimary/Math/...) that lengthen Windows paths and complicate scripts, every project lives at a single top level using standard visual prefixes: EDU -, JOC -, NAS -, and PERS -.

This guarantees natural alphabetical sorting in File Explorer, short paths in the CLI terminal, and instant automatic categorization inside the Coordinator.

## What each generated output provides

- **WORKSPACE_INDEX.json (Structured database)**: Holds all projects, word counts, Git status, commits from the last 14 days, pending tasks, and health warnings for any automation or agent.
- **WORKSPACE_DASHBOARD.md (< 2,000-word global map for AI)**: Lets the agent answer cross-project questions ("what priority task do I have in EDU?") by reading a single short file instead of scanning 50 folders.
- **WORKSPACE_DASHBOARD.html (Self-contained, mobile-friendly interactive dashboard)**: 4 tabs (Projects, Pending tasks with priority detection, 14d Activity, and Audit), progress bars, Git-changes filter, and responsive design ready to inspect from mobile over VPN.
- **extra-projects.json (Local projects outside Git)**: Lets you index sensitive or local-only folders (e.g., home automation) in the same dashboard with a LOCAL badge, without pushing them to GitHub or triggering false audit alerts.

## Designed for CLI workflows (no IDE lock-in)

Each project modal includes three practical actions for terminal users (AGY CLI, Claude Code, Codex, Gemini CLI): Copy cd command, Copy path, and Copy CLI prompt.

The prompt button automatically builds a contextual handoff containing the project name, current Checkpoint, top pending task, audit warnings, and—if the file exceeds 2,000 words—the exact instruction to compact history into HISTORIC_SESSIONS.md.

## Mobile Coordinator viewer over private VPN (Tailscale Serve + read-only nginx)

Never expose WORKSPACE_DASHBOARD.html to the public Internet (not even behind a password, and never with tailscale funnel). On your 24/7 node, serve the dashboard folder locally using a read-only (:ro) nginx:alpine container bound strictly to 127.0.0.1.

Then publish it exclusively inside your private tailnet with tailscale serve. You get HTTPS access from your phone or tablet with zero open router ports and zero external exposure.

### docker-compose.yml (read-only nginx) + Tailscale Serve

```yaml
# docker-compose.yml (on the 24/7 node)
services:
  coordinator-viewer:
    image: nginx:alpine
    restart: unless-stopped
    ports:
      - "127.0.0.1:8088:80"
    volumes:
      - /path/to/workspace:/usr/share/nginx/html:ro

# Publish only inside your private tailnet (never funnel):
tailscale serve --bg http://127.0.0.1:8088
```
