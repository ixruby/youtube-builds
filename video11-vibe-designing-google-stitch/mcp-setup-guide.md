# Stitch MCP Setup Guide

How to connect Google Stitch to your coding agents via Model Context Protocol (MCP)
for bidirectional design-to-code workflows.

---

## What MCP Enables

With MCP, your coding agent can:
- **List** your Stitch projects
- **Get** specific project details and screens
- **Pull** the design.md blueprint into your codebase
- **Generate** new screens from your agent
- **Sync** design changes bidirectionally

Without MCP (e.g., Google AI Studio export), you only get a one-way push.

## Setup: Google Antigravity

1. In Stitch, click **Export** (top right)
2. Click **MCP** / **Set up MCP**
3. Select **Antigravity** from the list
4. Click **Create API Key**
5. Copy the generated key
6. Open Antigravity
7. Click **MCP Servers** (top right)
8. Search for **Stitch**
9. Click **Install**
10. Paste your API key
11. Verify: Click **Tools** to see Stitch tools available

### Available MCP Tools in Antigravity
- `list_projects` -- List all Stitch projects
- `get_project` -- Get project details by ID
- `get_screen` -- Get a specific screen
- `generate_screen` -- Generate a new screen
- `get_updates` -- Pull latest changes from Stitch

## Setup: Claude Code

1. In Stitch, click **Export** --> **MCP** --> **Set up MCP**
2. Select **Claude Code** (or generic MCP)
3. Click **Create API Key**
4. Copy the generated key
5. Add to your Claude Code MCP config:

```json
{
  "mcpServers": {
    "stitch": {
      "command": "npx",
      "args": ["-y", "@anthropic-ai/stitch-mcp-server"],
      "env": {
        "STITCH_API_KEY": "your-api-key-here"
      }
    }
  }
}
```

Note: The exact package name and configuration may vary. Check the Stitch
MCP documentation for the latest setup instructions for Claude Code.

6. Restart Claude Code
7. Verify: Ask Claude Code to list your Stitch projects

## Setup: Cursor

1. In Stitch, click **Export** --> **MCP** --> **Set up MCP**
2. Select **Cursor** from the list
3. Click **Create API Key**
4. Copy the generated key
5. Follow Cursor's MCP server configuration to add the Stitch server
6. Paste your API key in the configuration
7. Restart Cursor
8. Verify by asking Cursor to list your Stitch projects

## Workflow: Bidirectional Development

### Initial Setup
```
1. Design in Stitch
2. Export via MCP to your coding agent
3. Agent pulls design.md and screen data
4. Agent builds the real app based on design
5. Push to GitHub
```

### Ongoing Iteration
```
1. Make design changes in Stitch (new screen, updated colors, etc.)
2. In your coding agent, pull latest changes via MCP
3. Agent updates the live app to match new design
4. OR: Make code changes in your agent
5. Push design updates back to Stitch via MCP
```

### Example Commands in Your Agent

```
"Can you please list my Stitch projects?"
--> Agent uses list_projects MCP tool

"Pull the design file from my Stitch project"
--> Agent uses get_project to retrieve design.md

"Get the latest screens from Stitch and update our app"
--> Agent uses get_updates + get_screen tools

"Generate a new settings page in Stitch that matches our design system"
--> Agent uses generate_screen tool
```

## MCP vs Google AI Studio Export

| Feature | AI Studio Export | MCP Connection |
|---------|-----------------|----------------|
| Direction | One-way (push) | Two-way (sync) |
| Updates | Manual re-export | Pull changes anytime |
| Agents | AI Studio only | Any MCP-compatible agent |
| Setup | Click and go | API key + config |
| Best for | Quick prototypes | Production development |
| Design sync | No | Yes |
