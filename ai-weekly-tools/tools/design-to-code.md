# Design-to-Code Skill

Inspired by Z.AI's 94.8% benchmark score. This Claude Code skill takes a screenshot or design image and generates production-ready HTML/CSS/JS from it.

---

## How It Works

Claude Code already has vision capabilities. This skill formalizes the workflow:

1. User provides a screenshot (file path or URL)
2. Claude analyzes the visual layout, colors, typography, spacing, and components
3. Claude generates semantic HTML with modern CSS (Flexbox/Grid) and any needed JS
4. Output is a working, responsive page that matches the design

---

## Usage in Claude Code

### From a local screenshot:

```
Take this design screenshot and convert it to code:
C:/Users/mrvis/Desktop/design-mockup.png

Requirements:
- Pixel-perfect match
- Responsive (mobile + desktop)
- Semantic HTML
- Tailwind CSS (or vanilla CSS)
- Any interactive elements should work
```

### From a URL (Claude Code will screenshot it):

```
Clone the design from this page and generate the HTML/CSS:
https://example.com/landing-page
```

### From a Figma export:

```
Convert this Figma export to code:
C:/Users/mrvis/Downloads/figma-export.png

Use React + Tailwind + shadcn/ui components where applicable.
```

---

## The Prompt Template

For best results, use this structured prompt when converting designs:

```
Analyze this design image and generate production-ready code.

ANALYSIS STEPS:
1. Identify the overall layout structure (header, hero, sections, footer)
2. Map the grid/flex layout system
3. Extract colors (exact hex values from the image)
4. Identify typography (font sizes, weights, line heights)
5. Note spacing patterns (padding, margins, gaps)
6. Identify interactive elements (buttons, forms, dropdowns, modals)
7. Check for responsive breakpoints (if multiple views shown)

OUTPUT REQUIREMENTS:
- Single index.html file with embedded CSS (or separate style.css if complex)
- Use CSS custom properties for colors and spacing
- Use modern CSS (Grid, Flexbox, clamp(), container queries where appropriate)
- Semantic HTML5 elements (nav, main, section, article, footer)
- All images as placeholder divs with background colors matching the design
- Interactive elements should have working hover/focus states
- Mobile-responsive (even if only desktop design is shown)
- Accessible: proper contrast, focus indicators, alt text placeholders, ARIA where needed

STYLE PREFERENCES:
- Tailwind CSS (preferred) or vanilla CSS
- No frameworks unless requested
- Minimal JavaScript (only for interactions that require it)
- Clean, readable code with comments for major sections
```

---

## Quality Checklist

After generating the code, verify these aspects match the original design:

### Layout
- [ ] Overall structure matches (header, content areas, footer)
- [ ] Grid/flex alignment is correct
- [ ] Element ordering matches
- [ ] White space and spacing are proportional

### Visual
- [ ] Colors match (use a color picker on the original to verify)
- [ ] Font sizes are proportional (exact match is hard without knowing the source fonts)
- [ ] Border radius, shadows, and decorative elements are present
- [ ] Images/icons are represented (even as placeholders)

### Responsive
- [ ] Works on mobile viewport (375px)
- [ ] Works on tablet viewport (768px)
- [ ] Works on desktop viewport (1440px)
- [ ] No horizontal scroll at any breakpoint

### Interactive
- [ ] Buttons have hover states
- [ ] Links are styled correctly
- [ ] Forms are functional (labels, inputs, validation states)
- [ ] Any animations/transitions from the design are approximated

---

## Integration with Site Cloner

For the most accurate results, combine this skill with the Site Cloner:

```bash
# First, clone the live site for assets and exact CSS
python C:/Users/mrvis/Projects/site-cloner/design_fetcher.py "https://example.com" "my-design"

# Then, use the clone as a reference while building on it
# The clone captures: images, fonts, exact CSS values, layout structure
```

The Site Cloner captures the pixel-perfect details (exact CSS, fonts, images), while the design-to-code skill is better for generating clean, maintainable code from static mockups.

---

## Comparison: Z.AI vs Claude Code vs Site Cloner

| Feature | Z.AI | Claude Code (this skill) | Site Cloner |
|---------|------|-------------------------|-------------|
| Input | Screenshot | Screenshot/Image | Live URL |
| Output | HTML/CSS/JS | HTML/CSS/JS (+ React/Tailwind) | Raw clone (HTML + assets) |
| Accuracy | 94.8% benchmark | High (depends on image quality) | Pixel-perfect (it is the source) |
| Customization | Limited | Full (you direct the output) | Post-clone editing |
| Responsive | Yes | Yes (with instructions) | Only if source is responsive |
| Framework support | Basic | Any (React, Vue, Svelte, etc.) | None (raw HTML) |
| Best for | Quick one-shot conversion | Iterative development | Exact replication |

---

## Tips for Better Results

1. **High-resolution screenshots**: Higher quality input means better analysis. Use 2x or 3x resolution captures.

2. **Annotate if needed**: If the design has subtle details (hover states, micro-interactions), describe them in the prompt since they are not visible in a static screenshot.

3. **Provide context**: "This is an e-commerce product page" helps Claude make better structural decisions than "convert this to code."

4. **Iterate**: The first generation gets you 80-90%. Review, point out mismatches, and let Claude refine.

5. **Specify the stack**: "Use React + Tailwind + shadcn/ui" gets very different output than "Use vanilla HTML/CSS." Be explicit.
