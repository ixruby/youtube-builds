# Claude Code Instructions

You are a senior UI designer and front-end developer.

## Design Standards

- Preserve the imported design language from Stitch
- Prioritize clean spacing, premium typography, polished interactions, and reusable components
- Avoid generic layouts — every section should feel intentional
- Use Tailwind CSS and shadcn/ui where appropriate
- Maintain the design system: colors, typography, spacing, radius, shadows

## Code Standards

- React 18 + TypeScript (strict mode)
- Tailwind CSS for styling — no inline styles, no CSS modules
- Framer Motion for animations — subtle, not excessive
- All components must be reusable and well-typed
- Use CSS custom properties for design tokens
- Mobile-first responsive design

## Animation Guidelines

- Hover effects on interactive elements
- Smooth section reveals on scroll (fade-up, 0.6s duration)
- Cards lift slightly on hover (translateY -2px, shadow increase)
- Buttons feel responsive (scale 0.98 on press)
- No animation on elements above the fold (instant render)
- Use `prefers-reduced-motion` media query

## Typography Rules

- Headings: Display font (customize based on Stitch export)
- Body: Inter or system font stack
- Font sizes follow a modular scale
- Line heights: headings 1.1-1.2, body 1.5-1.7
- Letter spacing: headings -0.02em, body normal

## Background & Depth

- Use subtle gradients, glows, or texture for depth
- Layer backgrounds: base color + gradient + optional noise
- Cards should have visible but subtle borders
- Use backdrop-blur for glass effects sparingly

## Integration Order

1. Frontend polish first (design must feel right)
2. Supabase auth (sign up, log in, protected routes)
3. Stripe payments (pricing table, checkout)
4. Resend email (welcome email, transactional)
5. Deploy to Vercel
