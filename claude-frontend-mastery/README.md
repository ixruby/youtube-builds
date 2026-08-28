# Claude Code Frontend Design Mastery

**Source:** [7 Levels of Claude Code Front-End Design](https://youtu.be/1PXFAFMgdns)

A systematic, 7-level methodology for creating professional, non-generic front-end designs using Claude Code. Includes a buildable demo app (Argus -- a social media intelligence SaaS), reusable skills, automation scripts, and a site teardown toolkit.

## What This Is

Most people get stuck at Level 1 -- typing a vague prompt into Claude Code and getting generic purple-gradient AI slop. This project implements the full 7-level progression system taught in the video, giving you:

1. **Reusable Claude Code skills** for design quality enforcement
2. **A site teardown/cloning pipeline** that grabs HTML + CSS + JS from any site
3. **A component library integration workflow** (21st.dev, CodePen, Monae)
4. **The Argus demo app** built through all 7 levels as a reference
5. **Automation scripts** for the entire design workflow

## The 7 Levels

| Level | Name | Core Technique | Key Unlock |
|-------|------|---------------|------------|
| 1 | The Prompt | Basic prompting + plan mode | Learn frameworks, design vocabulary |
| 2 | The Skill Injector | UIUX Pro Max + frontend-design skills | Color theory, typography, anti-slop rules |
| 3 | The Visual Director | Screenshots as design references | Show, don't just tell |
| 4 | The Cloner | HTML/CSS/JS source teardown | Learn how pros build sites |
| 5 | The Customizer | Custom assets + component mixing | Original character via AI art + components |
| 6 | The Tool Wielder | Stitch, Figma, paper.design, pencil.dev | Visual iteration outside the terminal |
| 7 | The Architect | Custom WebGL, shaders, 3D | Frontier-level design (aspirational) |

## Tech Stack

- **Framework:** Astro (static site, fast, great for landing pages)
- **Styling:** Tailwind CSS 4
- **Animations:** GSAP (GreenSock) + CSS transitions
- **Fonts:** Google Fonts (Inter + Playfair Display)
- **Components:** Sourced from 21st.dev patterns
- **AI Art:** MidJourney / Kling 3.0 / VO3.1 for hero imagery
- **Visual Tools:** Google Stitch, Figma, paper.design

## Architecture

```
claude-frontend-mastery/
  skills/                  # Claude Code skills (.md prompts)
    uiux-promax.md         # Anti-slop design enforcement skill
    site-teardown.md       # Full CSS/JS extraction skill
    component-scout.md     # Component discovery + integration skill
  scripts/
    teardown.py            # Automated site HTML/CSS/JS extractor
    clone-site.sh          # One-command site cloning pipeline
    component-fetch.js     # Fetch components from 21st.dev
  templates/
    level-1-basic.html     # Level 1: Basic prompt output (the "before")
    level-4-clone.html     # Level 4: Clone-based template
    level-5-custom.html    # Level 5: Custom hero + components
  src/
    index.html             # The final Argus landing page (Level 6 quality)
    styles.css             # Custom styles + glassmorphism + animations
    animations.js          # GSAP scroll animations + counters + loading
  designs/                 # Cloned site references go here
  assets/                  # Images, videos, fonts
  package.json
  .env.example
```

## Quick Start

```bash
# 1. Install dependencies
npm install

# 2. Start dev server
npm run dev

# 3. Open http://localhost:3000
```

## Using the Skills in Claude Code

```bash
# Load the UIUX Pro Max skill
/skills/uiux-promax.md

# Load the site teardown skill
/skills/site-teardown.md

# Or just tell Claude Code:
# "Use the UIUX Pro Max skill to redesign this page"
# "Use the site teardown skill on https://example.com"
```

## Using the Teardown Script

```bash
# Extract HTML + CSS + JS from any website
python scripts/teardown.py https://openhands.ai --output designs/openhands/

# One-command clone
bash scripts/clone-site.sh https://example.com my-clone-name
```

## The Design Workflow (Repeatable Process)

1. **Find inspiration** -- Browse awwwards.com, godly.website, Pinterest, Dribbble
2. **Take screenshots** -- Capture sections you like from 3-5 sites
3. **Teardown the best one** -- Run the teardown script to get HTML/CSS/JS
4. **Clone as template** -- Use Claude Code + teardown data to recreate it
5. **Learn the techniques** -- Ask Claude Code "how did they do X?"
6. **Customize with AI art** -- Generate hero images with MidJourney/etc.
7. **Add components** -- Pull from 21st.dev, CodePen, customize them
8. **Iterate visually** -- Use Stitch/Figma for quick visual experiments
9. **Polish the details** -- Loading animations, scroll effects, counters, fonts
10. **Ship it**
