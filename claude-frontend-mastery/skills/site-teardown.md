# Site Teardown Skill for Claude Code

You are performing a complete site teardown. Your goal is to extract and understand every visual and technical detail of a target website so it can be accurately recreated or used as a template.

## Teardown Process

### Step 1: HTML Structure Analysis
When given HTML source code (via Ctrl+U or the teardown script):
- Identify the **document structure**: header, hero, sections, footer
- Map out the **component hierarchy**: what contains what
- Note all **class names** -- these reveal the CSS framework and naming conventions
- Identify **third-party libraries** loaded (GSAP, Three.js, Lenis, etc.)
- List all **asset references**: images, videos, fonts, icons

### Step 2: CSS Deep Dive
DO NOT use web_fetch for CSS files -- they will be summarized and lose detail.
Instead, FETCH THE FULL CSS FILES and analyze:
- **Color palette**: extract all color values (#hex, rgb, hsl, css variables)
- **Typography**: font-family, font-size, font-weight, line-height, letter-spacing
- **Spacing system**: margin/padding patterns (is it 8px grid? 4px?)
- **Layout technique**: CSS Grid vs Flexbox vs absolute positioning
- **Animations**: @keyframes, transitions, transform sequences
- **Responsive breakpoints**: @media queries and their values
- **Special effects**: backdrop-filter, mix-blend-mode, clip-path, gradients
- **CSS custom properties**: --variable definitions and usage

### Step 3: JavaScript Behavior Analysis
FETCH THE FULL JS FILES and identify:
- **Animation library**: GSAP timeline sequences, scroll triggers
- **Scroll behavior**: smooth scroll, parallax, Lenis/Locomotive
- **Intersection observers**: what triggers on scroll-in
- **Mouse interactions**: cursor effects, parallax on hover
- **Loading sequences**: how elements animate in on page load
- **Counter animations**: number counting effects
- **Video handling**: autoplay, lazy loading, mobile fallback

### Step 4: Design Token Extraction
Compile a design token reference:

```css
/* Colors */
--color-bg: #value;
--color-text: #value;
--color-accent: #value;
--color-muted: #value;

/* Typography */
--font-heading: 'FontName', serif;
--font-body: 'FontName', sans-serif;
--heading-size-xl: clamp(...)
--body-size: 1rem;

/* Spacing */
--space-section: 120px;
--space-component: 40px;
--space-element: 16px;

/* Effects */
--border-radius: Xpx;
--blur-amount: Xpx;
--transition-speed: 0.3s;
```

### Step 5: Technique Catalog
For each notable visual effect, document:
1. **What it looks like** (visual description)
2. **How it's built** (the specific CSS/JS technique)
3. **How to recreate it** (step-by-step for Claude Code)

## Output Format

After teardown, provide:
1. **Architecture summary** (1 paragraph)
2. **Design tokens** (CSS variables)
3. **Technique catalog** (numbered list)
4. **Recreation plan** (ordered steps to rebuild)
5. **Key learnings** (what makes this site special)

## Important Notes

- Always grab the FULL CSS and JS files, not summaries
- Look at the bottom of the HTML for script/style links
- CSS files often contain the entire design system
- JS files reveal the animation orchestration
- Compare mobile vs desktop versions when possible
