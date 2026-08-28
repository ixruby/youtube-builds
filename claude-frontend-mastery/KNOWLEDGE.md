# KNOWLEDGE.md - Key Learnings

Distilled knowledge from "7 Levels of Claude Code Front-End Design" by Chase (Chase AI).

---

## Core Thesis

Claude Code (and AI in general) produces generic, template-like front-end designs by default. This is not AI's fault -- it's a **prompting and direction problem**. The solution is a systematic 7-level progression that transforms you from someone who types "make me a landing page" into a creative director who uses AI as a tool.

The key insight: **"AI has no taste" is wrong. More accurately, most people can't articulate their taste because they lack the visual vocabulary. Building that vocabulary is the real skill.**

---

## The 7 Levels (Detailed)

### Level 1: The Prompt
**What:** You type a vague prompt into Claude Code.
**Result:** Generic purple-gradient AI slop.
**Root cause:** No design direction, no framework preference, no visual vocabulary.
**Fix:** Use plan mode to force yourself to think about design decisions. Ask questions when you don't understand something.
**Skills to build:** Descriptive prompts, framework awareness, basic design vocabulary.

### Level 2: The Skill Injector
**What:** Load specialized skills (like UIUX Pro Max) that inject design knowledge into Claude Code.
**Result:** Better color theory, typography, spacing. Still looks like an AI template, but a designed one.
**Key tool:** UIUX Pro Max skill (52K+ stars on GitHub) -- essentially a checklist of design best practices.
**Limitation:** Skills improve the floor but don't raise the ceiling. Output still generic.
**Skills to build:** Evaluating output with a designer's eye, turning visual critiques into text prompts.

### Level 3: The Visual Director
**What:** Show Claude Code screenshots of designs you like instead of just describing them.
**Result:** Much closer to target designs. Major unlock: images + text + skills > text alone.
**Key insight:** "Show, don't just tell." Text descriptions of visual concepts are inherently lossy.
**Inspiration sources:**
- awwwards.com (creative/award-winning sites)
- godly.website (infinite scroll design gallery)
- Pinterest (surprisingly good for SaaS landing pages)
- Dribbble (dribbble.com, with 3 b's)
**Limitation:** The "vibe gap" -- screenshots get you ~50% there. The translation from screenshot to code is lossy.
**Trap:** Endless screenshot-prompt-compare loop. Diminishing returns.

### Level 4: The Cloner
**What:** Go below the surface. Extract HTML + CSS + JS from sites you admire. Use source code as the reference.
**Result:** Much more accurate recreations. You learn HOW things are built.
**Key technique:** Ctrl+U on any website to see HTML. CSS and JS links are at the bottom.
**Critical detail:** Do NOT use web_fetch for CSS/JS files -- it uses a smaller model that summarizes. Get the FULL files.
**Educational value:** This is where real learning happens. You discover techniques like grid backgrounds, glassmorphism, GSAP animations, parallax -- things you didn't know existed.
**Process:**
1. Find a site you love
2. Grab the HTML (Ctrl+U)
3. Identify CSS/JS file links
4. Give everything to Claude Code
5. Ask "how did they do X?"
6. Clone it, then customize
**Trap:** The "clone ceiling" -- copying without understanding. If you can't explain WHY something works, you haven't learned.

### Level 5: The Customizer
**What:** Add original character. Custom AI art, unique components, personal flair.
**Result:** Your site stops looking like anyone else's. It reflects YOUR creative vision.
**Key activities:**
- Generate hero art with MidJourney (concept art tied to product story = "visual storytelling")
- Pull components from 21st.dev, CodePen, Monae
- Add video backgrounds (Kling 3.0 or VO3.1, 15s loop, subtle motion)
- Custom Google Fonts (browse fonts.google.com)
- Polish details: loading animations, scroll counters, shimmer effects, ticker dividers
**Performance tip:** Video backgrounds on desktop only. Mobile gets the still image.
**Design tip:** Use the same start+end frame for AI video generation to get near-seamless loops.
**Mindset shift:** You're no longer copying. You're creating. The template is just the starting point.

### Level 6: The Tool Wielder
**What:** Use visual design tools outside of Claude Code for faster iteration.
**Tools:**
- Google Stitch (free, AI-powered visual canvas for front-end)
- Figma (industry standard, MCP integration with Claude Code)
- paper.design (visual editor)
- pencil.dev (real-time visual editing alongside code, works with VS Code/Cursor)
**Process:** Iterate visually in these tools, then bring results back to Claude Code.
**Key insight:** This level is really about creative expression. You now have all the skills and tools. The terminal constraint is gone. You iterate until it feels like YOURS.
**The 20-minute tinkering session:** After all previous levels, final polish takes ~20 min of small adjustments: fonts, loading timing, shimmer effects, scroll bar, counter speeds.

### Level 7: The Architect (Aspirational)
**What:** Custom WebGL, shaders, 3D experiences.
**Result:** Websites that look like video games.
**Reality check:** This is where professional design teams play. Not achievable solo with AI (as of March 2026).
**Inspiration:** Browse awwwards.com "Sites of the Day" and "Sites of the Month."
**Purpose:** Know what the frontier looks like. Maybe AI will unlock this in a few years.

---

## Anti-Slop Design Rules

1. **NO purple/blue gradients** -- #1 AI design tell
2. **NO centered-everything heroes** -- use asymmetric layouts
3. **NO default system fonts** -- always load a custom font pairing
4. **NO generic CTAs** ("Get Started", "Learn More") -- be specific
5. **NO identical card grids** -- vary your layouts
6. **NO rainbow gradient buttons** -- single accent color with glow hover
7. **NO stock placeholder images** -- use contextual AI-generated art

---

## Techniques Catalog

### CSS Techniques
- **Grid background:** `background-image: linear-gradient(rgba(255,255,255,0.03) 1px, transparent 1px)` repeated for X and Y
- **Glassmorphism:** `backdrop-filter: blur(12px); background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.1);`
- **Radial glow:** `radial-gradient(ellipse at 70% 40%, rgba(accent, 0.08), transparent 60%)`
- **Ticker/marquee:** `overflow: hidden; white-space: nowrap;` with `@keyframes` translateX animation
- **Shimmer light effect:** Pseudo-element with gradient, `translateX(-100%)` to `translateX(100%)` on hover
- **Gradient text:** `background: linear-gradient(...); -webkit-background-clip: text; -webkit-text-fill-color: transparent;`

### JavaScript Techniques
- **Scroll progress bar:** `(scrollY / (scrollHeight - innerHeight)) * 100` mapped to width
- **Animated counters:** IntersectionObserver triggers `requestAnimationFrame` count-up
- **Staggered entrance:** Elements with `data-delay` attributes, `setTimeout` chains after page load
- **Navbar blur on scroll:** Toggle `.scrolled` class with `backdrop-filter` when `scrollY > threshold`
- **Video background mobile fallback:** CSS media query hides `<video>`, shows `<img>` on small screens

### Typography Techniques
- **Font pairing:** Display/serif heading (Playfair Display, Fraunces) + clean sans body (Inter, Geist, Satoshi)
- **Fluid sizing:** `font-size: clamp(2rem, 5vw, 4rem)` for responsive headings
- **Tight headings:** `letter-spacing: -0.02em` for large text
- **Section labels:** Small, uppercase, accent-colored, letter-spaced (`0.1em`)

---

## Design Workflow (Repeatable)

```
1. Find inspiration (awwwards, godly, Pinterest, Dribbble)
2. Screenshot the best 3-5 sites
3. Teardown the #1 pick (HTML + CSS + JS)
4. Clone as template in Claude Code
5. Ask "how did they do X?" for every interesting effect
6. Replace visuals with your own AI-generated art
7. Swap components from 21st.dev / CodePen
8. Add loading animations, counters, tickers
9. Polish fonts, colors, spacing, hover states
10. Iterate in Stitch/Figma for visual experiments
11. Final pass: responsive, performance, consistency
12. Ship it
```

---

## Resource Links

- **UIUX Pro Max Skill:** GitHub (52K+ stars) -- design enforcement prompt for Claude Code
- **Inspiration:** awwwards.com, godly.website, Pinterest, dribbble.com
- **Components:** 21st.dev, CodePen, Monae, shadcn/ui, Aceternity UI, Magic UI
- **Visual Tools:** Google Stitch (free), Figma, paper.design, pencil.dev
- **AI Art:** MidJourney (v7+), DALL-E, Kling 3.0 (video), VO3.1 (video)
- **Fonts:** fonts.google.com
- **Video Source:** https://youtu.be/1PXFAFMgdns

---

## Key Quotes

> "AI has no taste. True, but actually most people have no taste, and because of that problem, they can't articulate it to Claude Code."

> "If you don't know what right looks like, how is Claude Code supposed to figure it out?"

> "We need to learn how to actually clone them properly and get the underlying code that is powering [these sites]."

> "The process of cloning it and then figuring out how to actually copy these things comes with some huge benefits... you get exposed to the actual code that is happening beneath the surface."

> "It's these little small things that truth be told, most people won't even actually notice at all. Yet, when you combine all of them, what you eventually get is something that looks coherent."

> "Whether or not you used AI as the tool, the point is it was crafted. It's got just like all those little things."
