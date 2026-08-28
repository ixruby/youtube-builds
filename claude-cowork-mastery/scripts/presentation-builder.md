# Presentation Builder Command

Paste this into Claude Code to generate a branded slide deck from your notes.

---

## Command

```
Build a presentation from my notes below. Follow these steps exactly:

STEP 1 -- STRUCTURE
Read my notes and organize them into a logical slide sequence:
- Slide 1: Title slide (presentation title, subtitle, date, my name)
- Slides 2-N: Content slides (one key point per slide, max 5 bullet points each)
- Second-to-last slide: Summary / Key Takeaways (3-5 bullets)
- Last slide: Thank you / Contact / Next steps

Aim for 8-15 slides total. Each slide should be digestible in 30 seconds.

STEP 2 -- DESIGN
Build each slide as an HTML section using these brand settings:

Brand colors:
- Primary: [YOUR_PRIMARY_COLOR]
- Secondary: [YOUR_SECONDARY_COLOR]
- Accent: [YOUR_ACCENT_COLOR]
- Background: #FFFFFF
- Text: #1A1A1A

Font: Inter (import from Google Fonts), fallback to system sans-serif.
Slide dimensions: 1280x720px (16:9 aspect ratio).

STEP 3 -- IMAGES
For slides that benefit from a visual, generate an image prompt and use it to describe what image should go there. Write the prompt in an HTML comment next to a placeholder div.

If Krea AI API is available (KREA_API_KEY environment variable set), generate images using:
```
curl -X POST https://api.krea.ai/v1/generate \
  -H "Authorization: Bearer $KREA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "...", "width": 640, "height": 360}'
```

If no API key, use placeholder boxes with the image description text inside.

STEP 4 -- BUILD
Generate a single self-contained HTML file with:
- All CSS inline (no external stylesheets except Google Fonts)
- Keyboard navigation (left/right arrows to move between slides)
- Slide counter in the bottom-right corner (e.g., "3 / 12")
- Smooth transitions between slides
- Print-friendly: each slide on its own page when printed to PDF
- Presenter notes hidden on screen but visible in print

STEP 5 -- OUTPUT
Save the file to: ./presentations/[TOPIC-SLUG]-YYYY-MM-DD.html

Then open it in the browser using Playwright MCP for a preview.

---

MY NOTES:
[PASTE YOUR NOTES HERE]
```

---

## Customization

Replace these placeholders before first use:

| Placeholder | Replace With | Example |
|-------------|-------------|---------|
| `[YOUR_PRIMARY_COLOR]` | Your brand's primary hex color | `#2563EB` |
| `[YOUR_SECONDARY_COLOR]` | Your brand's secondary hex color | `#7C3AED` |
| `[YOUR_ACCENT_COLOR]` | Your brand's accent hex color | `#F59E0B` |
| `[PASTE YOUR NOTES HERE]` | Your raw notes, bullet points, or outline | (your content) |

## Krea AI Setup

1. Sign up at [krea.ai](https://krea.ai)
2. Get your API key from the dashboard
3. Set it in your shell: `export KREA_API_KEY=your_key_here`
4. Add to your `.bashrc` or `.zshrc` for persistence

Without the API key, presentations still work perfectly -- you just get placeholder boxes instead of generated images.

## Advanced Options

Add these to the command for extra features:

**Add speaker notes:**
```
For each slide, also write 2-3 sentences of speaker notes. Include them as hidden elements that appear when printing.
```

**Add animations:**
```
Add subtle entrance animations to bullet points (fade in from left, 0.3s delay between each).
```

**Export to PDF:**
```
After generating the HTML, use Playwright MCP to open it and print to PDF at ./presentations/[TOPIC-SLUG]-YYYY-MM-DD.pdf
```

**Match a specific style:**
```
Style this presentation like an Apple keynote: dark background (#000000), white text, large centered titles, minimal bullets, heavy use of full-bleed images.
```

## Example Input

```
Notes for Q1 2026 Business Review:

Revenue hit $142K, up 23% from Q4
Three new enterprise clients signed
Churn dropped from 8% to 4.2%
Launched v2.0 of the platform
Mobile app downloads: 15,000 in Q1
Team grew from 5 to 8 people
Key risk: infrastructure costs growing faster than revenue
Q2 priorities: reduce hosting costs, launch API marketplace, hire 2 more engineers
```

This produces a clean 10-12 slide deck with charts, highlights, and a clear narrative arc.
