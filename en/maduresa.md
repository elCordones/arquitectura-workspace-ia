# Evolution, Current Maturity & MIAE 2.1 Framework

> An architecture is only truly useful when it also explains what broke along the way, what is battle-tested in daily use, and what is still under exploration.

## How the system evolved (from 2 layers to today's architecture)

- **Phase 1 · Basic continuity**: One PROJECT_STATUS.md per project and global rules in GEMINI.md. Solved context loss within each project, but lacked a global index or size ceiling.
- **Phase 2 · Multi-device 3-2-1 sync**: While switching between desktop and teaching laptop, generic sync clients over .git were dropped in favor of the dual channel (Private GitHub + GDPR rclone) with a 24/7 Docker home node.
- **Phase 3 · Visual governance (Coordinator)**: With 50 projects, folders alone weren't enough: scan_projects.py was created to index status, Git health, 14-day activity, priority tasks, and CLI prompts in a static HTML file.
- **Phase 4 · Bounded memory (300 / 2,000 words)**: After comparing the system with Juanjo de Haro's Expanded Memory and measuring our real workspace (16,000 words in a single project!), we added PROFILE.md + notes/INDEX.md, automatic Audit ceiling checks, and lossless rotation.

## Current maturity status by component

| Component | Status | Real-world evidence | Notes / Limitations |
| --- | --- | --- | --- |
| Flat taxonomy + word-capped PROJECT_STATUS.md | 🟢 Production-proven | 51/51 projects indexed, ceiling audited automatically | Requires discipline to archive into HISTORIC_SESSIONS.md at session close. |
| Shared Profile & Notes (<= 400w) | 🟢 Production-proven | 327 combined words synced via Git | Long notes should be moved to notes/<topic>.md to stay under 400w. |
| Workspace Coordinator (scan_projects.py) | 🟢 Production-proven | HTML + MD + JSON in ~10s for 51 repos, 0 dependencies | Static (read-only); edits are delegated to the CLI agent. |
| Private GitHub + GDPR rclone dual channel | 🟡 In operational transition | Stable daily sync across PC, laptop, and NAS | Needs migration to a personal Google Cloud OAuth Client ID during 2026. |
| 24/7 Docker Node + Btrfs Snapshots | 🟢 Production-proven | Operational 15-minute sync cycles | Equally applicable to a Linux Mini-PC or Raspberry Pi. |
| Mobile Coordinator viewer over VPN (Tailscale) | 🔵 Roadmap | HTML already adapted as a mobile PWA | Read-only nginx container exposed solely on the private network still pending. |
| Local conversation search (transcript.jsonl) | 🔵 Roadmap | Design phase | Will enable searching past decisions without loading full chats into context. |

## AI usage disclosure under the MIAE 2.1 framework

Following Juan José de Haro's Generative AI Integration Framework (MIAE 2.1), we disclose the actual division of work per component rather than using a generic label:

- **Level 4 · Co-creation (Overall)**: The architecture originates from David Cordones' real-world experience operating 50+ projects, audited, challenged, and refined through iterative two-way dialogue with the agent (AGY CLI). The author makes all technical, privacy, scope, and validation decisions.
- **Level 4–5 · Technical supervision in generation**: The static site generator, SVG vector diagrams, and adaptation into 5 languages were built with advanced AI assistance under human specification, review, privacy auditing, and final validation.

MIAE 2.1: https://jjdeharo.github.io/miae/en/
