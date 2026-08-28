# Actions — Step-by-Step Build Checklist

## Phase 1: Setup

- [ ] Clone this repo / copy to your project directory
- [ ] Run `npm install`
- [ ] Copy `.env.example` to `.env`
- [ ] Run `npm run dev` to verify the template loads

## Phase 2: Design in Stitch

- [ ] Collect design inspiration from Dribbble, Pinterest, or live websites
- [ ] Screenshot specific sections you like (hero layouts, typography, color palettes)
- [ ] Open [stitch.withgoogle.com](https://stitch.withgoogle.com)
- [ ] Choose "Web" and upload your reference screenshots
- [ ] Write a natural prompt: "Create a premium landing page for [your product] using these references"
- [ ] Generate 3+ variations
- [ ] Combine the best parts: layout from version A, fonts from B, colors from C
- [ ] Refine the design system: fonts, colors, spacing, corner radius
- [ ] If a section is close but not right — screenshot it and tell Stitch what to change
- [ ] Get the design to 80-90% right before exporting

## Phase 3: Export and Import

- [ ] Export code/project files from Stitch
- [ ] Drop exported files into `designs/stitch-export/`
- [ ] Extract design tokens: colors, fonts, spacing, radius
- [ ] Update `src/styles/design-system.css` with your extracted tokens
- [ ] Update `tailwind.config.ts` if custom colors/fonts needed
- [ ] Update `index.html` with your font Google Fonts links

## Phase 4: Build with Claude Code

- [ ] Ensure `CLAUDE.md` is in the project root (already included)
- [ ] Tell Claude: "I've created this design in Stitch. Turn it into a polished production-ready site."
- [ ] Let Claude build based on the Stitch export + design system tokens
- [ ] Review output — does it match the Stitch design?

## Phase 5: Polish

- [ ] **Background**: Add subtle gradients, glows, or texture for depth
- [ ] **Motion**: Add hover effects, smooth scroll reveals, card lifts, button press feedback
- [ ] **Typography**: Revisit heading font — does it feel premium enough?
- [ ] **Spacing**: Check section padding, card padding, element gaps
- [ ] **Responsive**: Test mobile, tablet, and desktop breakpoints
- [ ] **Dark/Light**: Verify both themes look polished

## Phase 6: Product Features

- [ ] **Supabase**: Create a project at [supabase.com](https://supabase.com)
- [ ] **Supabase**: Copy project URL and anon key to `.env`
- [ ] **Supabase**: Test sign up and sign in flows
- [ ] **Stripe**: Create products and prices in [Stripe Dashboard](https://dashboard.stripe.com)
- [ ] **Stripe**: Copy publishable key to `.env`
- [ ] **Stripe**: Update `PRICING_TIERS` in `src/lib/stripe.ts` with real price IDs
- [ ] **Stripe**: Test checkout flow
- [ ] **Resend**: Sign up at [resend.com](https://resend.com) and get API key
- [ ] **Resend**: Set up welcome email (use Supabase Edge Function or API route)

## Phase 7: Deploy

- [ ] Push code to GitHub
- [ ] Connect repo to [Vercel](https://vercel.com)
- [ ] Add environment variables in Vercel project settings
- [ ] Deploy and test production URL
- [ ] Set up custom domain (optional)
- [ ] Verify Stripe webhooks point to production URL

## Phase 8: Post-Launch

- [ ] Add analytics (Vercel Analytics, PostHog, or Plausible)
- [ ] Set up error tracking (Sentry)
- [ ] Add sitemap and SEO meta tags
- [ ] Test Core Web Vitals
- [ ] Share and collect feedback
