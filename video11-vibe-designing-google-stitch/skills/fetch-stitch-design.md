# Skill: Fetch Stitch Design

When the user asks to "fetch from Stitch", "pull the Stitch design",
"get my Stitch project", or similar:

## If MCP is connected (Stitch MCP tools available)

1. List the user's Stitch projects:
   - Use the Stitch MCP `list_projects` tool
   - Show project names, IDs, and last updated dates

2. If user specifies a project, pull it:
   - Use `get_project` to retrieve project details
   - Use `get_screen` for each screen
   - Save the design.md to the current project root

3. Generate development files:
   - Run `python design-to-tailwind.py design.md .` to generate Tailwind config
   - Create a `design-tokens.css` for CSS variable usage
   - Report what was pulled and generated

## If MCP is NOT connected

1. Ask the user to export from Stitch:
   - "Export your Stitch project as a ZIP file or copy the design.md to clipboard"
   - Provide the MCP setup instructions from mcp-setup-guide.md

2. If user provides a ZIP file:
   - Run `./scripts/stitch-to-project.sh <zip> <project-name>`
   - Parse the extracted design.md
   - Generate Tailwind config and CSS variables

3. If user pastes design.md content:
   - Save it to `./design.md`
   - Run the design-to-tailwind.py converter
   - Report the generated tokens

## After Fetching

Always:
- Read the design.md and summarize the design system
- List the screens/pages defined
- Confirm the color palette and typography
- Ask if the user wants to start building from this design
