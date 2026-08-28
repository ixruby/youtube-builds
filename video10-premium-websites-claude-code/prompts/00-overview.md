# Prompt System Overview

These prompts implement the Level 3 workflow for building premium websites with Claude Code.

## Usage Order

1. **01-hero.md** -- Hero section with video background
2. **02-features.md** -- Feature/benefits grid
3. **03-testimonials.md** -- Social proof section
4. **04-cta.md** -- Call to action section
5. **05-footer.md** -- Minimal premium footer
6. **06-normalize.md** -- APPLY LAST: Unifies all sections into one cohesive brand

## How to Use

### Manual (Copy-Paste)
1. Open Claude Code
2. Paste prompt 01, let Claude build the hero
3. Paste prompt 02, let Claude add features below the hero
4. Continue through 05
5. Paste prompt 06 to normalize everything
6. Add your real content and video assets

### Automated (Build Script)
```bash
python scripts/build-site.py my-project-name
```
This generates a single combined prompt file you can feed to Claude Code all at once.

## Customization

- Swap any section prompt for a component from 21st.dev or similar
- Add or remove sections as needed
- Edit the normalization prompt to match your brand colors
- The accent color (default: #6366f1 indigo) can be changed in 06-normalize.md
