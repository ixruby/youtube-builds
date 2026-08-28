# Key Insights & Best Practices

## Fundamental Insight: Design Before Code

The single most important takeaway: **design is the missing step in most AI coding workflows**. The gap between what you imagine and what AI builds is not a coding problem -- it is a communication problem that design solves.

Most people's workflow:
```
Vague idea --> Prompt AI --> Get wrong output --> Tweak endlessly
```

Correct workflow:
```
Idea --> Visual design --> Iterate design --> Export blueprint --> AI builds correctly
```

## The Design.md Blueprint

The most powerful artifact Stitch produces is not the visual preview -- it is the **design.md file**. This is a portable, AI-readable markdown document that stores your entire design system:

- Color palette with exact hex values
- Typography rules (fonts, sizes, weights)
- Spacing and layout rules
- Component definitions and patterns
- Overview of what the design represents

**Analogy:** Like an architectural blueprint for a contractor. The contractor does not need you to explain how many rooms, where the windows go, or where the doors are. The blueprint communicates everything. The design.md does the same for AI coding agents.

**Why it matters:** Any AI agent that reads the design.md can:
- Build matching components without guessing
- Add new elements that follow the established style
- Understand the visual language of your project instantly

## Best Practices

### 1. Be Specific in Design Prompts
Do not say "build me a dashboard." Instead, describe:
- Specific screens you want (mission overview, trajectory, weather, logs)
- Data types and sources
- Responsive requirements (mobile, tablet, desktop)
- Visual style (dark mode, color palette, animations)

If overwhelmed, start simple and add complexity incrementally. Stitch docs have effective prompting guides.

### 2. Use URL Extraction for Brand Consistency
Paste an existing website URL into Stitch to extract:
- Color scheme
- Typography
- General visual vibe

This ensures new designs complement existing brand assets.

### 3. Iterate in Design, Not in Code
Every iteration in Stitch is free and fast (seconds). Every iteration in a coding agent costs credits and time (minutes). Do your visual exploration in Stitch first.

### 4. Export One Page at a Time to AI Studio
When exporting to Google AI Studio:
- Select specific screens, not all at once
- Complex multi-page exports (5+ pages) can overload AI Studio
- Build page-by-page for best results
- One export took 12 minutes and still missed sections

### 5. Use MCP for Ongoing Projects
- Google AI Studio export = one-way push (good for quick prototypes)
- MCP connection = bidirectional sync (good for real projects)
- With MCP, changes in Stitch can be pulled into your coding agent
- Changes in your coding agent can be pushed back to Stitch

### 6. Use Redesign Mode for Existing Sites
If you have an existing app or website, use Stitch's Redesign mode (Nanobanana) to:
- Screenshot your existing UI
- Use it as a starting point
- Build additions that match the existing style

### 7. Prototype Before Building
Always use the prototype feature (play button) before exporting:
- Click through the entire user journey
- Verify navigation flows make sense
- Check responsive behavior across device sizes
- Identify missing screens or connections

### 8. Connect to GitHub for Version Control
Push your AI Studio builds to GitHub, then open in Antigravity or Claude Code. This enables:
- Version history of your app
- Collaboration
- Bidirectional MCP workflow with Stitch

## Model Selection Guide

| Model | Use Case |
|-------|----------|
| Gemini Flash | Quick designs, simpler layouts, speed priority |
| Gemini Pro | Complex dashboards, multi-component pages, quality priority |
| Redesign (Nanobanana) | Rebuilding from existing screenshots or sites |
| ID8 | When you have a problem but no visual idea yet |
| Live | Rapid conversational iteration |

## Credit Conservation Strategy

Stitch is free for design iteration. Coding agents cost credits. The optimal strategy:

1. Spend time in Stitch (free) getting the design perfect
2. Only export to coding agent (credits) when design is finalized
3. Use the design.md to reduce back-and-forth with the coding agent
4. This reduces total build time and credit consumption significantly
