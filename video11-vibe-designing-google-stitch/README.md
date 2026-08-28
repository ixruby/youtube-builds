# Vibe Designing with Google Stitch

**Source:** YouTube video by Callum (Wanderloots)
**Topic:** Design-first workflow using Google Stitch before AI coding (vibe coding)
**Date Built:** 2026-04-07

## Core Concept

**Vibe Designing** is the step that should happen *before* vibe coding. Instead of jumping straight into building with AI coding tools, you first visualize and design your app in Google Stitch, iterate until it matches your vision, then hand off a precise blueprint to your coding agent.

> "If you've ever looked at what your AI built and you thought 'that's not what I meant,' you didn't have a coding problem. You had a design problem."

## Tools & Platforms Covered

| Tool | Role |
|------|------|
| **Google Stitch** (stitch.withgoogle.com) | AI-powered UI design generator with infinite canvas |
| **Google AI Studio** (aistudio.google.com) | Full-stack vibe coding platform (export target) |
| **Google Antigravity** | AI coding agent with MCP support |
| **Claude Code** | AI coding agent with MCP support |
| **MCP (Model Context Protocol)** | Bidirectional connection between Stitch and coding agents |
| **Figma** | Design export target |
| **Jules** | Async AI coding agent (export target) |

## Stitch Features Demonstrated

### Design Modes
- **Gemini Flash** -- High-quality HTML designs (faster)
- **Gemini Pro** -- More complex designs with thinking capabilities
- **Redesign (Nanobanana)** -- Take screenshots as starting point
- **ID8 Mode** -- Bring a problem, Stitch helps construct a plan
- **Live Mode** -- Real-time conversation with AI, changes happen as you talk

### Canvas Features
- Infinite canvas for multi-screen design
- URL paste to extract color schemes and typography from existing sites
- Mobile, tablet, and desktop responsive previews
- Direct text editing on elements
- AI-powered element modification (click element, change with AI)
- Animation support (pulse, transitions)
- Reference image uploads and mood boarding
- Screen management (add, remove, swap screens)
- "Imagine a new screen" AI suggestion feature

### Prototype Mode
- Instant prototype generation (play button)
- Interactive clickthrough between screens
- Hotspot visualization for buttons/links
- Screen connection editing (link elements to screens)
- Mobile/tablet/desktop preview switching
- Responsive hover interactions

### Design System (design.md)
- Portable AI-readable markdown file
- Contains: colors, typography, spacing rules, component definitions
- Acts as architectural blueprint for AI coding agents
- Any agent reading it can build matching components
- Editable and supports multiple design systems simultaneously

### Export Options
1. **Google AI Studio** -- One-way push, sends HTML + images
2. **Figma** -- Design file export
3. **Jules** -- Async coding agent export
4. **ZIP download** -- All files bundled
5. **Copy to clipboard** -- Quick code copy
6. **MCP connection** -- Bidirectional sync with coding agents
7. **Project brief** -- Requirements document generation
8. **Shareable prototype** -- Interactive preview link with remix capability

## Workflow Summary

```
Idea --> Stitch (Design & Iterate) --> Export --> Coding Agent (Build Real App)
```

1. Come up with the idea
2. Use Stitch to design it visually
3. Iterate: tweak colors, layout, animations, screens
4. Preview with interactive prototype
5. Export blueprint to your coding agent of choice
6. Build the real app with the design as your guide

## Key Architecture: One-Way vs Two-Way

| Method | Direction | Best For |
|--------|-----------|----------|
| Google AI Studio export | One-way (Stitch --> AI Studio) | Quick prototypes, simple apps |
| MCP connection | Two-way (Stitch <--> Agent) | Ongoing development, complex apps |

## Limitations Noted

- Google AI Studio struggles with 5+ complex pages exported simultaneously (12+ min builds, missing sections)
- Workaround: export and build one page at a time
- Google AI Studio export is one-way only (no sync back)
- MCP solves the bidirectional sync problem
