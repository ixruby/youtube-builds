# Claude Co-work Mastery System

Based on "5 Insane Claude Co-work Use Cases" by Jack Roberts.

## What This Is

A collection of Claude Code commands, templates, and workflows that turn Claude into a full operating system for your daily work. Each script is a standalone command you paste into Claude Code to automate a real task.

## Use Cases Covered

| # | Use Case | Script | What It Does |
|---|----------|--------|-------------|
| 1 | Computer Use | (native Claude feature) | Controls browser and desktop apps via screenshots |
| 2 | Dispatch | (native Claude feature) | Controls your phone remotely |
| 3 | Projects | `templates/project-setup.md` | Persistent memory workspaces with custom instructions |
| 4 | Presentations | `scripts/presentation-builder.md` | Generates branded slide decks from notes using Krea AI |
| 5 | Email Triage | `scripts/email-triage.md` | Reads, categorizes, and drafts replies to unread emails |
| 6 | Morning Brief | `scripts/morning-brief.md` | Daily briefing: weather, emails, calendar, news, quote |
| 7 | Analytics | `scripts/analytics-dashboard.md` | Builds interactive HTML dashboards from any data source |

## Tech Stack

- **Claude Code** (CLI) -- the execution engine for all scripts
- **MCP Servers** -- Gmail, Google Calendar, Slack, Stripe, Supabase, etc.
- **Krea AI API** -- image generation for presentation slides
- **Playwright MCP** -- browser automation for computer use tasks
- **HTML/CSS/JS** -- output format for dashboards and presentations

## Reliability Hierarchy

From the video, always prefer tools in this order:

```
1. MCP connections    (most reliable -- direct API access)
2. Local file access  (fast, no network needed)
3. Computer use       (least reliable -- screenshot-based, use as fallback)
```

## Quick Start

1. Open Claude Code in your terminal
2. Copy any script from `scripts/` into a Claude Code chat
3. Claude executes it using your connected MCPs
4. Output lands in your local filesystem or connected services

## File Map

```
claude-cowork-mastery/
  README.md                          -- You are here
  KNOWLEDGE.md                       -- Key learnings and best practices
  ACTIONS.md                         -- Step-by-step implementation checklist
  scripts/
    morning-brief.md                 -- Daily briefing command
    email-triage.md                  -- Email categorization and drafting
    presentation-builder.md          -- Slide deck generation
    analytics-dashboard.md           -- Interactive dashboard builder
  templates/
    project-setup.md                 -- Claude Projects configuration template
```
