# Evolution & Current Maturity Status

> An architecture is only truly useful when it also explains what broke along the way, what is battle-tested in daily use, and what is still under exploration.

## How the system evolved (from 2 layers to today's architecture)

- **Phase 1 · Basic continuity**: One PROJECT_STATUS.md per project and global rules in GEMINI.md. Solved context loss within each project, but lacked a global index or size ceiling.
- **Phase 2 · Multi-device 3-2-1 sync**: While switching between desktop and teaching laptop, generic sync clients over .git were dropped in favor of the dual channel (Private GitHub + GDPR rclone) with a 24/7 Docker home node.
- **Phase 3 · Visual governance (Coordinator)**: With 50 projects, folders alone weren't enough: scan_projects.py was created to index status, Git health, 14-day activity, priority tasks, and CLI prompts in a static HTML file.
- **Phase 4 · Bounded memory (350 / 400 / 2,000 words)**: After comparing the system with Juan José de Haro's Expanded Memory and with the teaching communities ChatGPT-IA-edu and Vibe Coding Educativo—and measuring our real workspace (16,000 words in a single project!)—we added PROFILE.md + notes/INDEX.md, automatic Audit ceiling checks, and lossless rotation.

## Current maturity status by component

| Component | Status | Real-world evidence | Notes / Limitations |
| --- | --- | --- | --- |
| Flat taxonomy + word-capped PROJECT_STATUS.md | 🟢 Production-proven | +50 projects indexed, ceiling audited automatically | Requires discipline to archive into HISTORIC_SESSIONS.md at session close. |
| Shared Profile & Notes (<= 400w) | 🟢 Production-proven | ~330 combined words synced via Git | Long notes should be moved to notes/<topic>.md to stay under 400w. |
| Workspace Coordinator (scan_projects.py) | 🟢 Production-proven | HTML + MD + JSON in ~10s for +50 repos, 0 dependencies | Static (read-only); edits are delegated to the CLI agent. |
| Private GitHub + GDPR rclone dual channel | 🟡 In operational transition | Stable daily sync across PC, laptop, and NAS | Needs migration to a personal Google Cloud OAuth Client ID during 2026. |
| 24/7 Docker Node + Btrfs Snapshots | 🟢 Production-proven | Operational 15-minute sync cycles | Equally applicable to a Linux Mini-PC or Raspberry Pi. |
| Mobile Coordinator viewer over VPN (Tailscale) | 🟢 Production-proven | nginx:alpine container (:ro) on 127.0.0.1 + tailscale serve | Private HTTPS access inside the tailnet only; never expose with funnel. |
| Local conversation search (transcript.jsonl) | 🟢 Production-proven | kit/search_transcripts.py script (0 dependencies) | Keyword, regex, or role search without loading full chats into context. |

Want to see the detailed human–AI breakdown by component (MIAE 2.1 framework), the teaching communities, or our privacy policy? Visit Credits &amp; transparency. (credits.md)
