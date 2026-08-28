# Design Normalization Prompt

Use this AFTER assembling all sections to unify the design into one cohesive brand.

---

Review the entire website and normalize it so it feels like one single designer built every section. Apply these rules globally:

**Spacing System:**
- Section vertical padding: 120px desktop, 80px mobile
- Between elements in a section: 24px, 32px, 48px, or 64px (consistent scale)
- Container max-width: 1200px, centered with auto margins
- Horizontal padding: 24px on mobile, 48px on tablet, auto centering on desktop

**Typography:**
- Font family: Inter (or your chosen font) everywhere -- no mixing
- Heading sizes: h1 = clamp(2.5rem, 5vw, 4rem), h2 = clamp(2rem, 4vw, 3rem), h3 = 1.5rem
- Body: 1rem (16px), line-height 1.7
- Small text: 0.875rem
- Weights: 700 for headings, 600 for subheadings/labels, 400 for body
- Muted text: rgba(255,255,255,0.6) everywhere -- no random opacity values

**Colors:**
- Background: #0a0a0a as base, #050505 for footer, #111 for card backgrounds
- Text: white for headlines, rgba(255,255,255,0.8) for body, rgba(255,255,255,0.6) for muted
- Accent: ONE brand color used consistently for buttons, links, highlights
- Borders: rgba(255,255,255,0.08) everywhere

**Buttons:**
- Primary: brand color background, dark text, border-radius 12px, padding 14px 32px
- Secondary: transparent with border, same radius
- Hover: all buttons have same transition timing (0.2s ease)

**Shadows:**
- Cards: none by default, subtle shadow on hover if used
- If shadow is used anywhere, use same shadow values everywhere

**Corner Radius:**
- Cards: 16px
- Buttons: 12px
- Inputs: 10px
- Small elements (tags, badges): 8px
- Be consistent -- no mixing of 8px cards with 24px cards

**Animations:**
- Entrance animation: fade-in + translateY(20px) with 0.6s ease-out
- Stagger between siblings: 0.1-0.15s
- Hover transitions: 0.2s ease
- No bouncing, no elastic easing -- smooth and premium only

**Overall:**
- Remove any section that feels out of place
- Ensure visual density is consistent (no section feels too cramped or too sparse compared to others)
- All section backgrounds should flow naturally into each other
