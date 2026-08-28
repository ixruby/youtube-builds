# Step-by-Step Actionable Checklist

## Phase 1: Setup & Preparation

- [ ] Go to [stitch.withgoogle.com](https://stitch.withgoogle.com)
- [ ] Choose your target platform: **Mobile App** or **Desktop Web App**
- [ ] If you have an existing brand/site, paste the URL to extract color scheme and typography
- [ ] Write your design prompt (see Prompt Engineering section below)
- [ ] Select your model:
  - Gemini Flash for quick/simple designs
  - Gemini Pro for complex/multi-page designs
  - Redesign for screenshot-based rebuilds
  - ID8 if you need help planning
  - Live for conversational iteration

## Phase 2: Design in Stitch

- [ ] Generate initial design from your prompt
- [ ] Review the design system (design.md) that Stitch creates
- [ ] Check each generated screen against your vision
- [ ] Click on individual screens to modify them:
  - [ ] Update text content directly
  - [ ] Click elements and use "Change with AI" for modifications
  - [ ] Add animations to key elements
  - [ ] Upload reference images if needed
- [ ] Use "Imagine a new screen" for AI-suggested additions
- [ ] Edit the design.md if you want to adjust global styles

## Phase 3: Prototype & Validate

- [ ] Click the Play button (top right) to generate interactive prototype
- [ ] Click through every screen and verify navigation flows
- [ ] Enable hotspots to see interactive elements
- [ ] Test in all viewport modes:
  - [ ] Desktop
  - [ ] Tablet
  - [ ] Mobile
- [ ] Connect any unlinked screens (edit mode --> select element --> connect to screen)
- [ ] Verify hover states and animations work as expected
- [ ] Share prototype link with stakeholders if needed (toggle share on)

## Phase 4: Export

### Option A: Google AI Studio (Quick Prototype)
- [ ] Select the specific screen(s) you want to export (do NOT export all at once for complex apps)
- [ ] Click Export --> Google AI Studio
- [ ] AI Studio opens with HTML and image files pre-loaded
- [ ] Click "Build" or type "make this real"
- [ ] Wait for build (5-12 minutes depending on complexity)
- [ ] If multiple pages: export and build one page at a time
- [ ] Add backend APIs as needed (e.g., NASA APIs, Stripe, etc.)
- [ ] For secrets/API keys, use AI Studio's secret management

### Option B: MCP Connection (Ongoing Development)
- [ ] Click Export --> MCP
- [ ] Select your coding agent (Antigravity, Claude Code, Cursor, etc.)
- [ ] Click "Create API Key"
- [ ] Copy the generated API key
- [ ] In your coding agent:
  - **Antigravity:** Settings --> MCP Servers --> Search "Stitch" --> Install --> Paste key
  - **Claude Code:** Add Stitch MCP server to config with API key
  - **Cursor:** Add Stitch MCP server to config with API key
- [ ] Verify connection by listing Stitch projects from your agent
- [ ] Pull design.md into your coding agent
- [ ] Build the app using the design as reference
- [ ] When you update Stitch, pull changes into your agent

### Option C: Other Exports
- [ ] **Figma:** Export --> Figma (for further design work)
- [ ] **Jules:** Export --> Jules (for async background building)
- [ ] **ZIP:** Export --> Download ZIP (for manual use)
- [ ] **Clipboard:** Export --> Copy to clipboard (for pasting into any tool)
- [ ] **Project Brief:** Export --> Generate project brief (requirements doc)

## Phase 5: Build the Real App

- [ ] Use the design.md as the foundation for your coding agent
- [ ] Build screen-by-screen, matching the Stitch design
- [ ] Reference the design.md for colors, typography, spacing
- [ ] Push to GitHub for version control
- [ ] If using MCP: sync changes bidirectionally between Stitch and your agent

## Prompt Engineering for Stitch

### Minimal Prompt Structure
```
Build a [type of app] for [purpose].
```

### Better Prompt Structure
```
Build a [type of app] for [purpose].

Screens:
- [Screen 1 name]: [what it shows]
- [Screen 2 name]: [what it shows]
- [Screen 3 name]: [what it shows]

Style: [adjectives -- dark, minimal, futuristic, warm, etc.]
Make it responsive for desktop, tablet, and mobile.
```

### Advanced Prompt Structure
```
Build a [type of app] for [purpose].

Screens:
- [Screen 1]: [detailed description with data types]
- [Screen 2]: [detailed description with data types]
- [Screen 3]: [detailed description with data types]

Design requirements:
- Color palette: [specific colors or reference URL]
- Typography: [font preferences]
- Animations: [specific animation preferences]
- Layout: [grid, sidebar, tabs, etc.]
- Responsive: desktop, tablet, mobile

Data sources: [APIs, databases, etc.]
User interactions: [hover states, click actions, etc.]
```

### Tips from the Video
- Start simple, add complexity incrementally
- Use adjectives to "set the vibe" (e.g., tactical, minimal, sci-fi)
- Describe specific screens you want
- Use another AI tool to brainstorm features before writing the prompt
- Check the Stitch docs for their effective prompting guide
