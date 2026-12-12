# 3-Layer Bounded Memory & Shared Notes

> Having 50 projects does not saturate an agent's memory because they are never loaded all at once. The real danger is a single PROJECT_STATUS.md growing unchecked session after session.

## Anatomy of the 3 active layers + cold archive

| Layer | Files | Ceiling | When loaded | Primary role |
| --- | --- | --- | --- | --- |
| Layer 1 · Fixed rules | GEMINI.md / CLAUDE.md / AGENTS.md | ~350 words | Always (startup) | Continuity protocol, GDPR rules, and word-ceiling policy. |
| Layer 2 · Shared experience | PROFILE.md + notes/INDEX.md | <= 400 words | Always / cross-project | Operating environment, preferred tools, and decisions valid across all projects. |
| Layer 3 · Live project state | PROJECT_STATUS.md | <= 2,000 words | Only when entering the project | Active specifications, latest session, exact Checkpoint, and [ ] tasks. |
| Cold archive (lossless) | HISTORIC_SESSIONS.md | Unlimited | On demand only | Historical session logs and old [x] lists. 0 tokens at session startup. |

## Cross-project shared notes without duplication

A correction made while working on one project (for example: "don't suggest VS Code buttons because I work in the CLI", or "migrate rclone to a personal OAuth client") should carry over to every other project. That lives inside the central configuration repository (workspace-config/) in two ultra-short files: PROFILE.md (~160 words) and notes/INDEX.md (~170 words).

Whenever a cross-project note grows past 5–8 lines, it is moved into its own file under notes/&lt;topic&gt;.md and INDEX.md keeps only a one-line link. That keeps the shared layer consistently around 300–400 words.

> **The real 16,000-word case (why a ceiling is essential)**: When we audited our own workspace before introducing the ceiling, the average across 50 projects looked healthy (1,042 words), yet one very active project with 33 accumulated sessions had reached 16,000 words (871 lines) and even contained verbatim duplicate tasks. Applying lossless rotation to HISTORIC_SESSIONS.md brought the live file down to 1,705 words while preserving 100% of the searchable history.

## Deterministic rotation vs "Sleep Agent" (overnight dreaming)

The Expanded Memory model proposes a daily AI review that re-reads conversations and consolidates layers. It is an excellent approach when combining many informal chats.

In our architecture, we keep maintenance deterministic with zero token cost: the agent updates PROJECT_STATUS.md at session wrap-up, and scan_projects.py automatically watches for any project exceeding 2,000 words, flagging it in the Audit tab and appending the compaction instruction to the CLI prompt button. Everything stays under direct human oversight.

## On-demand local search across transcripts (transcript.jsonl)

To avoid loading old conversations into the context window, the kit includes the optional script kit/search_transcripts.py (pure Python 3, 0 dependencies). It lets you locate specific decisions, commands, or snippets inside local transcript.jsonl and transcript_full.jsonl files by keyword, regex, or role.

When you need to recover a detail from a past session that did not make it into HISTORIC_SESSIONS.md, the agent only reads the exact matching snippet with its line number and conversation ID.

### Example usage of search_transcripts.py

```bash
python kit/search_transcripts.py "rclone crypt" --limit 10
python kit/search_transcripts.py "oauth|tailscale" --regex --role user --full
```
