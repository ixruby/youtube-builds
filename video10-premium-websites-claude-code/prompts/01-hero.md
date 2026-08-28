# Hero Section Prompt

Use this as your hero section prompt for Claude Code. Replace the bracketed placeholders with your actual product details.

---

Build a premium hero section with the following specifications:

**Layout:**
- Full viewport height (100vh) on desktop, auto height on mobile
- Centered content with generous whitespace
- Video background with dark overlay gradient (semi-transparent black to ensure text readability)

**Content:**
- Headline: [YOUR HEADLINE] -- large, bold, impactful (clamp between 3rem and 5rem)
- Subheadline: [YOUR SUBHEADLINE] -- lighter weight, muted color, max-width 600px
- Primary CTA button: [YOUR CTA TEXT] -- prominent, with hover animation
- Optional secondary CTA: text link or ghost button

**Video Background:**
- Accepts an MP4 file as background
- Autoplay, muted, loop
- Object-fit: cover
- Dark gradient overlay from bottom (at least 60% opacity at bottom, 30% at top)
- Fallback to static image if video fails to load

**Animation:**
- Headline fades in and slides up on load (0.8s ease-out)
- Subheadline fades in 0.2s after headline
- CTA fades in 0.4s after headline
- Smooth, not bouncy -- premium feel

**Typography:**
- Use Inter or a clean sans-serif
- Headline: 700 weight
- Subheadline: 400 weight, slightly muted (rgba white at 0.7)

**Responsive:**
- Stack vertically on mobile
- Reduce headline size on smaller screens
- Video still fills background on all sizes
