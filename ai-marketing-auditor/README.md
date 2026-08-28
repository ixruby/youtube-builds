# AI Marketing Auditor

A free AI-powered marketing audit system built as Claude Code skills. Runs 5 parallel agents to analyze any website and generates professional PDF reports -- the same work marketing agencies charge $5-10K/month for.

## What It Does

Drop in any website URL and get a comprehensive marketing audit covering:

- **Content & Messaging** -- tone, clarity, brand consistency, CTAs
- **Conversion Optimization** -- forms, funnels, friction points, trust signals
- **SEO & Discoverability** -- meta tags, schema markup, sitemap, Core Web Vitals
- **Competitive Analysis** -- direct/indirect/aspirational competitors, positioning gaps
- **Technical & Strategy** -- site speed, mobile experience, pricing, market fit

Each area is scored out of 100. Critical findings are flagged for immediate action. A branded PDF report is generated automatically.

## Install

1. Clone or copy this directory into your Claude Code project
2. Ensure Claude Code is installed and configured
3. No additional dependencies required -- everything runs through Claude Code's built-in tools

```bash
# Copy skills to your Claude Code project
cp -r skills/ ~/.claude/commands/
```

Or reference them directly from this directory by adding to your project's `.claude/settings.json`:

```json
{
  "commandPaths": ["C:/Users/mrvis/Projects/youtube-builds/ai-marketing-auditor/skills"]
}
```

## How to Use

### Full Marketing Audit (5 parallel agents)

```
/market-audit https://example.com
```

This runs all 5 agents simultaneously and produces a combined report with scores.

### Individual Skills

```
/market-seo https://example.com
/market-content https://example.com
/market-conversion https://example.com
/market-competitors https://example.com
/market-report-pdf
```

### Generate PDF Report

After running an audit, generate the branded PDF:

```
/market-report-pdf
```

### Cold Outreach

Use `templates/outreach-email.md` as a template to send free audit reports to potential clients.

## Skills Overview

| Skill | What It Does |
|-------|-------------|
| `market-audit` | Master skill -- runs all 5 agents in parallel, scores out of 100 |
| `market-seo` | Technical SEO audit (meta tags, schema, sitemap, Core Web Vitals) |
| `market-content` | Content analysis (copy, messaging, tone, CTAs, readability) |
| `market-conversion` | Conversion optimization (forms, funnels, friction, trust signals) |
| `market-competitors` | Competitive analysis (direct, indirect, aspirational competitors) |
| `market-report-pdf` | Generate branded PDF report from audit results |

## Business Model

1. Run free audits on local businesses (med spas, dentists, restaurants, gyms, agencies)
2. Send the PDF report as a cold outreach -- "I audited your site, here's what I found"
3. Close retainer clients at $2-5K/month to implement the fixes
4. Scale by running audits in batch across entire industries/cities

## File Structure

```
ai-marketing-auditor/
  README.md              -- This file
  KNOWLEDGE.md           -- Key learnings about AI marketing agencies
  ACTIONS.md             -- Step-by-step to start an agency with this tool
  skills/
    market-audit.md      -- Master audit (5 parallel agents)
    market-seo.md        -- SEO audit skill
    market-content.md    -- Content analysis skill
    market-conversion.md -- Conversion optimization skill
    market-competitors.md -- Competitive analysis skill
    market-report-pdf.md -- PDF report generator skill
  templates/
    outreach-email.md    -- Cold email template for sending audits
```

## Credits

Built from a YouTube tutorial on creating free AI marketing audit tools with Claude Code. Adapted and expanded into a full skill system.
