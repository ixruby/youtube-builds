# Features Section Prompt

Build a premium features/benefits section:

**Layout:**
- Dark background (#0a0a0a or similar near-black)
- Section padding: 120px top/bottom on desktop, 80px on mobile
- Grid layout: 3 columns on desktop, 1 column on mobile
- 48px gap between cards

**Cards:**
- Subtle border (1px solid rgba white at 0.08)
- Background slightly lighter than section (#111 or rgba white at 0.03)
- Border radius: 16px
- Padding: 40px
- Hover: subtle lift (translateY -4px) with transition and slightly brighter border

**Content per Card:**
- Icon at top (use Lucide icons or simple SVG -- keep it minimal)
- Feature title: 600 weight, white, 1.25rem
- Feature description: 400 weight, muted text (rgba white at 0.6), 1rem
- No buttons inside cards

**Section Header:**
- Small label/tag above heading (e.g., "FEATURES" in uppercase, small, muted, letter-spaced)
- Main heading: 2.5rem, bold, white
- Supporting text: muted, max-width 600px, centered

**Animation:**
- Cards fade in and slide up as they enter viewport (use Intersection Observer)
- Stagger: each card animates 0.15s after the previous one
- Section header animates in first
