# GEO Audit Tool

**Generative Engine Optimization** -- the discipline of making your brand visible, citable, and authoritative inside AI-generated answers from ChatGPT, Gemini, Perplexity, Copilot, and every other LLM-powered search surface.

## What is GEO?

Traditional SEO optimizes for Google's link-based index. GEO optimizes for a fundamentally different retrieval layer: the one where an LLM reads, summarizes, and cites sources on behalf of the user.

When someone asks ChatGPT "What is the best project management tool for startups?", the answer is synthesized from the LLM's training data, retrieval-augmented context, and web grounding. If your brand is not in that synthesis, you are invisible to a growing share of search traffic.

### Why GEO Matters

- **AI search is eating traditional search.** OpenAI, Google, and Perplexity are replacing "10 blue links" with direct answers. If your brand is not cited in those answers, you lose traffic you never even see in analytics.
- **No click-through required.** Users get answers without visiting your site. The only way to win is to *be* the answer.
- **Compounding invisibility.** LLMs train on what they find. If you are absent now, future models learn a world without you.
- **First-mover advantage.** GEO is where SEO was in 2005. Agencies that master it now own the next decade.

### GEO vs SEO

| Dimension | SEO | GEO |
|-----------|-----|-----|
| Target | Google/Bing index | LLM training data + retrieval |
| Goal | Rank on page 1 | Be cited in AI answers |
| Signals | Backlinks, keywords, page speed | Authority, structure, citability |
| Measurement | Rankings, CTR, impressions | AI mentions, citation frequency |
| Content format | Long-form blog posts | Structured, quotable, fact-dense |

## What This Tool Does

The GEO Audit Tool is a **12-skill system** for Claude Code that runs a comprehensive audit of any brand's AI visibility. It operates through 5 parallel sub-agents, each analyzing a different dimension of generative engine optimization.

### The 5 Audit Dimensions

1. **AI Citability Analysis** -- Is the brand mentioned when users ask AI chatbots relevant questions?
2. **Content Structure Audit** -- Does the site have schema markup, FAQ blocks, structured data that LLMs can parse?
3. **Authority Signals Check** -- Wikipedia presence, academic citations, news mentions, backlink profile.
4. **AI Search Optimization** -- How does the site actually appear in AI-generated answers today?
5. **Competitive AI Visibility** -- How does the brand compare to competitors in AI search results?

### Output

A branded HTML/PDF report with scores, recommendations, and a competitive comparison matrix.

## Installation

### Prerequisites

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) installed and authenticated
- Node.js 18+ (for Claude Code)
- Internet access (for live AI search queries)

### Setup

```bash
# Clone or copy this directory
cd C:/Users/mrvis/Projects/youtube-builds/geo-audit-tool/

# No dependencies to install -- this is a pure Claude Code skill system.
# The skills are markdown instruction files that Claude loads on demand.
```

### Register the Skills

Add the skill directory to your Claude Code project settings so the slash commands are available:

```jsonc
// .claude/settings.json or project config
{
  "skills": [
    "C:/Users/mrvis/Projects/youtube-builds/geo-audit-tool/skills/"
  ]
}
```

## Usage

### Full Audit

```
/geo-audit <website-url> [competitor1] [competitor2] [competitor3]
```

Example:
```
/geo-audit https://linear.app asana.com monday.com notion.so
```

This runs all 5 sub-agents in parallel and produces a combined report.

### Individual Skills

Run any dimension independently:

```
/geo-citability https://linear.app
/geo-content https://linear.app
/geo-authority https://linear.app
/geo-competitive https://linear.app asana.com monday.com
/geo-report                          # generates report from last audit
```

### Client Pitch

Use the pitch template to sell GEO audits:

```
Open templates/client-pitch.md and customize for your prospect.
```

## File Structure

```
geo-audit-tool/
  README.md              # This file
  KNOWLEDGE.md           # Skills vs Agents philosophy, progressive disclosure
  ACTIONS.md             # How to monetize GEO audits
  skills/
    geo-audit.md         # Master orchestrator (runs 5 parallel sub-agents)
    geo-citability.md    # Sub-agent 1: AI citation analysis
    geo-content.md       # Sub-agent 2: Content structure audit
    geo-authority.md     # Sub-agent 3: Authority signals check
    geo-competitive.md   # Sub-agent 4: Competitive AI visibility
    geo-report.md        # Report generator (HTML/PDF output)
  templates/
    client-pitch.md      # Email template for selling GEO services
```

## Credits

Built from concepts in "Why Anthropic Says Stop Building Agents -- Build Skills Instead". The architecture follows Anthropic's recommended pattern: one universal agent (Claude Code) enhanced with progressively-disclosed skill files, not a swarm of separate agents.
