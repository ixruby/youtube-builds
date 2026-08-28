# Knowledge — Key Learnings from the Video

## Core Insight

Most AI-generated websites look generic because people ask Claude Code to be both designer AND developer. These are two different jobs. Separate them:

- **Stitch 2.0** = Designer (visual direction, design system, iteration)
- **Claude Code** = Developer (implementation, polish, integration, shipping)

## Why AI Websites Look the Same

- Same hero sections, gradients, floating cards, generic startup vibe
- People type "build me a modern website" and expect unique results
- AI invents taste from nothing — it defaults to the average of everything it has seen
- The fix: give AI strong references to work from, not blank prompts

## The Design-First Workflow

### Step 1: Gather Inspiration (Not Optional)

- Browse Dribbble, Pinterest, real websites you admire
- Don't look for one perfect site — look for *pieces*:
  - Hero section from site A
  - Typography from site B
  - Dark theme from site C
  - Interactive element from site D
- Take screenshots of specific sections

### Step 2: Design in Stitch 2.0

- Upload reference screenshots
- Prompt naturally, not robotically:
  - "Create a premium landing page for my AI agency using these references as inspiration"
  - "I like the typography from this one, the hero layout from this one"
- Generate multiple variations (3+)
- Combine the best parts from each variation:
  - "Use typography from version 2, layout from version 1, visual style from version 3"
- Good design happens through iteration, not on the first try

### Step 3: Refine the Design System

Stitch defines rules behind the page:
- Colors
- Typography
- Button styles
- Spacing
- Corner radius
- Card styles
- Overall visual language

**Key insight**: Fonts matter more than people think. A stronger heading font alone can make a site feel 10x more premium.

**Screenshot editing trick**: If a section is close but not right, take a screenshot and tell Stitch what to change. This is more natural than describing from scratch.

### Step 4: Build with Claude Code

- Export from Stitch when design is 80-90% right
- Before generating code, set up a `CLAUDE.md` with quality standards
- Prompt: "Turn this Stitch design into a polished production-ready site. Keep the design system intact."
- Claude now has a strong foundation — it is not guessing what looks good

### Step 5: Polish (The Difference Maker)

1. **Backgrounds**: Subtle gradients, glows, texture add depth and character
2. **Motion**: Hover effects, smooth section reveals, card lifts, responsive buttons — subtle, not crazy
3. **Typography**: Revisit one more time. Yes, it matters that much.

### Step 6: Add Product Features

- Auth with Supabase (sign up, log in)
- Payments with Stripe (checkout, subscriptions)
- Email with Resend (welcome emails, transactional)
- Deploy with GitHub + Vercel

Now it is not just a pretty landing page — it is a real working product.

## Rules to Remember

1. **Never start from a blank prompt** — always start with real design references
2. **Design and code are separate jobs** — use the right tool for each
3. **Iterate visually** before coding — Stitch makes this fast
4. **Combine variations** — version 1 layout + version 2 fonts + version 3 colors
5. **Set quality standards** in CLAUDE.md — Claude performs to the standard you define
6. **Polish is not optional** — backgrounds, motion, and typography separate premium from generic
7. **80/20 rule** — get design to 80-90% in Stitch, then let Claude handle the rest
8. **Screenshot-based editing** — more natural than describing changes from scratch

## Tech Stack Summary

| Role | Tool |
|------|------|
| Design | Stitch 2.0 (stitch.withgoogle.com) |
| Build | Claude Code |
| Framework | React + TypeScript + Vite |
| Styling | Tailwind CSS + shadcn/ui |
| Animations | Framer Motion (subtle) |
| Auth | Supabase |
| Payments | Stripe |
| Email | Resend |
| Deploy | GitHub + Vercel |
