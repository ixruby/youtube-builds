# Skill: Design-First Build

When the user asks to build a new app, page, or component, follow
the design-first approach from the Vibe Designing workflow.

## Before Writing Any Code

1. Ask: "Do you have a design for this? (Stitch export, Figma, screenshot, or design.md)"

2. If YES:
   - Fetch the design (use fetch-stitch-design skill if from Stitch)
   - Read the design.md
   - List all screens and components defined
   - Confirm the build plan with the user
   - Build screen-by-screen, matching the design exactly

3. If NO:
   - Ask the user to describe what they want (screens, vibe, platform)
   - Suggest they use Stitch first: "Want to design this in Stitch first? It's free and will give us a better blueprint."
   - If they want to proceed without Stitch:
     - Create a design.md from their description (use design-system-template.md)
     - Confirm the design system before building
     - Build from the design.md

## During the Build

- Reference design.md for every visual decision
- Use exact hex colors from the palette (no approximations)
- Use the defined spacing scale (no arbitrary px values)
- Match typography exactly (font, size, weight, line-height)
- Follow the component patterns defined in the design system
- Build responsive breakpoints as specified

## After the Build

- Run validate-design-system.py to check consistency
- Report any deviations from the design.md
- Ask if the user wants to review in the browser
