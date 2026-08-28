# Knowledge Base: Skills vs Agents

## The Core Insight

Anthropic's recommendation is counterintuitive: **stop building agents. Build skills instead.**

The difference is architectural. An "agent" is a standalone program with its own loop, memory, and tooling. A "skill" is a markdown instruction file that makes an *existing* universal agent (Claude Code) an expert at a specific task -- on demand, only when needed.

## Why Skills Beat Agents

### The Agent Problem

When you build a multi-agent system, you get:

- **N separate codebases** to maintain
- **N sets of credentials** to manage
- **N failure modes** to debug
- **Coordination overhead** between agents (who talks to whom, in what order, with what context)
- **Context loss** at every handoff boundary

A 5-agent system is not 5x more capable. It is 5x more fragile.

### The Skill Solution

A skill is a markdown file. That is it. A `.md` file with structured instructions that tell Claude Code how to perform a specific task. When Claude loads a skill, it gains that expertise instantly -- no new process, no API call, no coordination protocol.

```
skills/
  geo-audit.md        # 1 file = 1 expert capability
  geo-citability.md   # loaded only when needed
  geo-content.md      # zero overhead when not in use
```

Benefits:

- **One agent, many skills.** Claude Code is the universal agent. Skills are its knowledge.
- **Zero infrastructure.** No servers, no Docker, no orchestration.
- **Progressive disclosure.** Only the relevant skill is loaded into context, keeping the context window clean.
- **Composable.** Skills can call other skills. The master `geo-audit.md` orchestrates 5 sub-skills.
- **Version-controlled.** Skills are files. They live in git. They diff cleanly.
- **Shareable.** Drop a skill file into any Claude Code project and it works.

## Progressive Disclosure

This is the key architectural principle. Claude Code does not load all skills at startup. It discovers them through slash commands and loads only what the user invokes.

### How It Works

1. User types `/geo-audit https://example.com`
2. Claude Code matches the command to `skills/geo-audit.md`
3. Only that skill's instructions are loaded into context
4. The skill can spawn sub-agents that load their own skills
5. When the task is done, the skill context is released

This means a system with 100 skills does not consume 100 skills worth of context. It consumes exactly the context needed for the current task.

### Why This Matters for GEO

A full GEO audit touches 5 different analysis domains. Without progressive disclosure, you would need to load all 5 sets of instructions upfront, wasting context on dimensions that might not even be relevant. With skills:

- The master skill loads first (lightweight orchestration instructions)
- It spawns 5 sub-agents, each loading only their own skill
- Each sub-agent works in its own context, maximizing available space for actual analysis
- Results are collected and passed to the report generator

## Skills + MCP: The Power Combo

Skills tell Claude *what to do*. MCP (Model Context Protocol) servers give Claude *tools to do it with*.

### The Pattern

```
Skill (instructions)  +  MCP Server (capabilities)  =  Expert Agent
```

Examples from this GEO tool:

| Skill | MCP Tool | Purpose |
|-------|----------|---------|
| geo-citability.md | WebSearch, WebFetch | Query AI chatbots for brand mentions |
| geo-content.md | Playwright MCP | Crawl site, extract schema markup |
| geo-authority.md | WebSearch | Check Wikipedia, news, citations |
| geo-competitive.md | WebSearch | Compare brand vs competitors |
| geo-report.md | Write tool | Generate HTML/PDF output |

### Why Not Just MCP?

MCP gives Claude hands. Skills give Claude a brain. Without the skill, Claude has tools but no strategy. Without MCP, Claude has strategy but no tools. Together: autonomous expert execution.

## Anatomy of a Good Skill

A well-written skill file has:

1. **Trigger definition** -- When should this skill activate? (slash command, file pattern, keyword)
2. **Context setup** -- What does Claude need to know before starting?
3. **Step-by-step instructions** -- The actual procedure, written as if briefing a senior engineer
4. **Output specification** -- What the final deliverable looks like
5. **Error handling** -- What to do when things go wrong
6. **Composition hooks** -- How this skill connects to other skills

### Anti-patterns

- **Too vague:** "Analyze the website" -- Claude doesn't know what to look for
- **Too rigid:** Step-by-step scripts that break if anything is unexpected
- **Too large:** A 5000-line skill that tries to do everything
- **No output spec:** Claude doesn't know when it's done or what "done" looks like

### The Sweet Spot

A skill should read like a briefing document for a competent specialist. Give them the mission, the methodology, the deliverable format, and the edge cases. Let them execute.

## Architecture of This GEO System

```
User
  |
  v
/geo-audit (master skill)
  |
  +---> Sub-agent 1: /geo-citability
  +---> Sub-agent 2: /geo-content
  +---> Sub-agent 3: /geo-authority    [all 5 run in parallel]
  +---> Sub-agent 4: /geo-competitive
  |
  v
Collect results
  |
  v
/geo-report (generates final deliverable)
```

The master skill is an orchestrator. It does not do analysis itself. It dispatches, collects, and hands off to the report generator. Each sub-agent is a focused specialist that loads its own skill and works independently.

This is the same pattern Anthropic recommends: **one conductor, many musicians, each reading their own sheet music.**
