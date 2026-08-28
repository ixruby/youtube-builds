# Stitch 2.0 + Claude Code Premium Website Workflow

> Stop asking Claude Code to be your designer. Use Stitch for design direction, Claude for execution.

Based on the YouTube tutorial teaching the **Stitch-to-Claude workflow** for building premium websites that don't look like generic AI output.

## The Problem

Most AI-generated websites look the same: same hero section, same gradients, same floating cards. That happens because people ask Claude Code to be both designer AND developer. Those are two different jobs.

## The Solution

1. **Stitch 2.0** (Google) handles design direction
2. **Claude Code** turns that design into a real product
3. This template provides the bridge between them

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | React 18 + TypeScript |
| Build | Vite 5 |
| Styling | Tailwind CSS 3 |
| Components | shadcn/ui |
| Animations | Framer Motion |
| Auth | Supabase Auth |
| Database | Supabase (PostgreSQL) |
| Payments | Stripe |
| Email | Resend |
| Deployment | Vercel |

## Architecture

```
stitch-claude-workflow/
├── designs/                    # Stitch exports go here
│   └── stitch-export/          # Drop your Stitch HTML/CSS here
├── src/
│   ├── components/
│   │   ├── ui/                 # shadcn/ui components
│   │   ├── landing/            # Landing page sections
│   │   │   ├── Hero.tsx
│   │   │   ├── Features.tsx
│   │   │   ├── SocialProof.tsx
│   │   │   ├── Testimonials.tsx
│   │   │   ├── Pricing.tsx
│   │   │   └── CTA.tsx
│   │   └── layout/
│   │       ├── Navbar.tsx
│   │       └── Footer.tsx
│   ├── lib/
│   │   ├── supabase.ts         # Supabase client
│   │   ├── stripe.ts           # Stripe integration
│   │   └── animations.ts       # Reusable motion presets
│   ├── styles/
│   │   └── design-system.css   # Design tokens from Stitch
│   ├── App.tsx
│   └── main.tsx
├── CLAUDE.md                   # Instructions for Claude Code
├── ACTIONS.md                  # Step-by-step workflow checklist
├── KNOWLEDGE.md                # Key learnings from the video
├── .env.example
├── package.json
├── tailwind.config.ts
├── tsconfig.json
└── vite.config.ts
```

## Quick Start

```bash
# 1. Install dependencies
npm install

# 2. Copy environment variables
cp .env.example .env

# 3. Fill in your keys in .env

# 4. Start development server
npm run dev

# 5. Open http://localhost:5173
```

## The Workflow

### Phase 1: Gather Inspiration
- Browse Dribbble, Pinterest, or live websites you admire
- Collect pieces: hero layouts, typography, color palettes, interactions
- Take screenshots of sections you like

### Phase 2: Design in Stitch
- Go to [stitch.withgoogle.com](https://stitch.withgoogle.com)
- Upload your reference screenshots
- Prompt naturally: "Create a premium landing page using these references as inspiration"
- Generate variations, remix the best parts from each
- Refine the design system: fonts, colors, spacing, corner radius

### Phase 3: Build with Claude Code
- Export from Stitch, drop files into `designs/stitch-export/`
- Claude Code reads the CLAUDE.md for quality standards
- Prompt: "Turn this Stitch design into a polished production-ready site"
- Polish: backgrounds, motion, typography

### Phase 4: Add Product Features
- Auth with Supabase
- Payments with Stripe
- Email flows with Resend
- Deploy with Vercel

## Design System

The template includes a pre-configured design system that you should customize based on your Stitch export:

- **Colors**: Premium dark theme with accent colors (customizable via CSS variables)
- **Typography**: Inter for body, plus a display font slot for headings
- **Spacing**: 4px base grid, consistent section padding
- **Radius**: Configurable corner radius for cards and buttons
- **Shadows**: Layered shadows for depth
- **Animations**: Subtle entrance animations, hover states, smooth reveals

## License

MIT
