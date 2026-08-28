# Vibe Design Workflow for Claude Code

Use this as a reference workflow when building any new app.
Follow the design-first approach before writing any code.

---

## Step 1: Define the Vision

Before opening Stitch or any coding tool, answer these questions:

1. **What is the app?** (one sentence)
2. **Who is it for?** (target user)
3. **What are the 3-5 core screens?**
4. **What is the visual vibe?** (2-3 adjectives)
5. **What platform?** (web, mobile, both)

Write these down. This becomes your Stitch prompt.

## Step 2: Design in Stitch

1. Go to stitch.withgoogle.com
2. Choose web or mobile
3. Paste your prompt (use the prompts from stitch-prompts.md as templates)
4. Select model (Pro for complex, Flash for simple)
5. Generate and iterate

Spend time here. This is free. Every change in Stitch saves you credits
and time in your coding agent later.

## Step 3: Export the Design

Choose your export path:

### For Quick Builds (Google AI Studio)
- Select screens one at a time
- Export to Google AI Studio
- Build each page individually
- Good for: prototypes, simple apps, demos

### For Real Projects (MCP)
- Set up MCP connection (see mcp-setup-guide.md)
- Connect to Claude Code or Antigravity
- Pull design.md into your project
- Good for: production apps, ongoing development

### For Manual Builds (ZIP/Clipboard)
- Export as ZIP or copy to clipboard
- Extract design tokens with design-to-tailwind.py
- Use design.md as your coding reference
- Good for: custom stacks, non-MCP workflows

## Step 4: Initialize the Project

Once you have the design exported:

```bash
# If using the ZIP export:
./scripts/stitch-to-project.sh ./export.zip my-project

# If you have a design.md, generate Tailwind config:
python scripts/design-to-tailwind.py ./design.md ./my-project

# Then scaffold with your preferred stack:
# /init-react my-project
# /init-next my-project
```

## Step 5: Build Screen by Screen

Do NOT try to build the entire app at once. Work screen by screen:

1. Start with the primary/home screen
2. Match the design exactly (colors, spacing, typography)
3. Add interactivity (navigation, hover states)
4. Move to the next screen
5. Validate with: `python scripts/validate-design-system.py design.md ./src`

## Step 6: Iterate

If you need design changes:
- **With MCP:** Make changes in Stitch, pull updates in your agent
- **Without MCP:** Re-export the changed screen, update your code
- Always keep design.md as the single source of truth for visual decisions

---

## Quick Reference: When to Use What

| Scenario | Tool |
|----------|------|
| "I have an idea but cannot picture it" | Stitch ID8 mode |
| "I know what I want it to look like" | Stitch Pro/Flash mode |
| "I want to rebuild an existing site" | Stitch Redesign mode |
| "I want to quickly iterate on details" | Stitch Live mode |
| "I need a fast prototype" | Stitch --> AI Studio |
| "I am building a real product" | Stitch --> MCP --> Claude Code |
| "I just need the design tokens" | Stitch --> ZIP --> design-to-tailwind.py |
