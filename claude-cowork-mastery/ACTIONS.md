# Implementation Checklist

Step-by-step plan to get every use case running. Work through these in order.

---

## Phase 1: Foundation (Do This First)

- [ ] **Install Claude Code CLI** if not already installed
- [ ] **Connect MCP servers** -- these are the backbone of everything:
  - [ ] Gmail MCP (for email triage and morning brief)
  - [ ] Google Calendar MCP (for morning brief and scheduling)
  - [ ] Slack MCP (if you use Slack)
  - [ ] Stripe MCP (for revenue analytics)
  - [ ] Supabase MCP (for database analytics)
  - [ ] Playwright MCP (for Computer Use fallback)
  - [ ] Figma MCP (for design workflows)
- [ ] **Verify MCP connections** -- run a simple test for each:
  - Gmail: ask Claude to list your 3 most recent emails
  - Calendar: ask Claude to show today's events
  - Stripe: ask Claude to show your current balance
- [ ] **Set up your first Claude Project** using `templates/project-setup.md`

## Phase 2: Morning Brief (Day 1)

- [ ] Copy `scripts/morning-brief.md` into a Claude Code chat
- [ ] Run it once manually to verify output
- [ ] Tweak the prompt to match your preferences (which news sources, timezone, etc.)
- [ ] Bookmark the command for daily use
- [ ] Optional: set a system reminder/alarm at your start time to run it

## Phase 3: Email Triage (Day 1-2)

- [ ] Copy `scripts/email-triage.md` into a Claude Code chat
- [ ] Run it on your current unread emails
- [ ] Review the categorization -- adjust the category definitions if needed
- [ ] Review the drafted responses -- adjust the tone instructions if needed
- [ ] Schedule to run 2x daily: 9:00 AM and 5:00 PM
- [ ] Never let Claude send emails directly -- always review drafts first

## Phase 4: Presentations (Day 3)

- [ ] Prepare your brand assets:
  - [ ] Primary and secondary brand colors (hex codes)
  - [ ] Font names (or "use system defaults")
  - [ ] Logo file path on your machine
- [ ] Get a Krea AI API key from krea.ai (for image generation)
- [ ] Set the API key in your environment: `export KREA_API_KEY=your_key_here`
- [ ] Copy `scripts/presentation-builder.md` into a Claude Code chat
- [ ] Test with a simple 5-slide deck
- [ ] Iterate on the style until it matches your brand

## Phase 5: Analytics Dashboard (Day 4)

- [ ] Identify which metrics you want to track:
  - [ ] Revenue (Stripe)
  - [ ] Users (Supabase)
  - [ ] Traffic (Google Analytics via Sheets export)
  - [ ] Custom KPIs
- [ ] Copy `scripts/analytics-dashboard.md` into a Claude Code chat
- [ ] Generate your first dashboard
- [ ] Open the HTML file in a browser to verify
- [ ] Save it with a date: `dashboard-2026-04-07.html`
- [ ] Set a weekly schedule to regenerate

## Phase 6: Claude Projects for Persistent Memory (Day 5)

- [ ] Create these projects (max 7-8 total):
  - [ ] **Daily Operations** -- morning brief, email triage, scheduling
  - [ ] **Client Communications** -- tone, templates, past emails
  - [ ] **Content Creation** -- LinkedIn posts, blog drafts, social media
  - [ ] **Business Analytics** -- dashboards, reports, KPIs
  - [ ] **Development** -- code projects, technical decisions, architecture
- [ ] For each project, write custom instructions (see template)
- [ ] Attach relevant files to each project:
  - [ ] LinkedIn post archive CSV to Content Creation
  - [ ] Brand guide PDF to Content Creation
  - [ ] Past client emails to Client Communications
  - [ ] Financial reports to Business Analytics

## Phase 7: LinkedIn Growth Hack (Day 6)

- [ ] Go to LinkedIn > Settings > Data Privacy > Get a copy of your data
- [ ] Select "Posts" and download the CSV
- [ ] Attach the CSV to your "Content Creation" Claude Project
- [ ] In the project instructions, add: "Match the tone, style, and formatting of my LinkedIn posts in the attached archive. Study which posts performed best and replicate those patterns."
- [ ] Test by asking Claude to write a LinkedIn post on a topic you care about
- [ ] Compare against your past posts -- it should sound like you

## Phase 8: Computer Use (As Needed)

- [ ] Only use when no MCP exists for the task
- [ ] Enable Computer Use in Claude settings
- [ ] Test with a simple task: "Open my browser and go to example.com"
- [ ] For Dispatch (mobile): set up the mobile companion if available
- [ ] Document any recurring computer-use tasks -- these are candidates for future MCP development

---

## Maintenance Schedule

| Task | Frequency | Time |
|------|-----------|------|
| Morning brief | Daily | Start of day |
| Email triage | 2x daily | 9:00 AM, 5:00 PM |
| Analytics dashboard | Weekly | Monday morning |
| Review Claude Projects | Monthly | First of month |
| Archive unused projects | Monthly | First of month |
| Update project instructions | As needed | When workflows change |
| Re-download LinkedIn archive | Quarterly | To capture new posts |
