# Key Learnings and Best Practices

Extracted from "5 Insane Claude Co-work Use Cases" by Jack Roberts.

---

## Core Principles

### 1. The Reliability Hierarchy

This is the single most important concept from the video. Always choose your approach in this order:

```
MCP connections  >  Local files  >  Computer use
```

- **MCP connections** are direct API integrations. They never fail due to UI changes, are fast, and return structured data. Use Gmail MCP over navigating to gmail.com.
- **Local files** are on your filesystem. Claude reads and writes them natively. No network latency, no API limits.
- **Computer use** (screenshot-based control) is a last resort. It is slow, brittle, and breaks when UIs change. Only use it when no MCP or file-based approach exists.

### 2. Project Limits

Never have more than 7-8 Claude Projects active at once. Each project consumes context window space. Too many projects dilute the quality of each one. Archive projects you are not actively using.

### 3. Projects Are Persistent Memory

Claude Projects let you attach custom instructions, files, and context that persist across every chat in that project. This is how you give Claude long-term memory about your business, tone, preferences, and workflows.

### 4. Token Limits Are Real

Scheduled tasks (email triage, morning briefs) consume tokens. Be strategic:
- Keep scheduled prompts short and focused
- Do not schedule tasks that require large context windows
- 2x daily is the sweet spot for email triage (9am and 5pm)
- Morning briefs run once at your start-of-day

---

## Use Case Deep Dives

### Computer Use

- Claude takes a screenshot, identifies UI elements, clicks/types to accomplish tasks
- Works with any application on your screen -- browsers, desktop apps, terminals
- Primary limitation: speed (each action requires a screenshot round-trip)
- Best for: one-off tasks where no API exists (filling out a web form, navigating a portal)
- Worst for: repetitive automated tasks (use MCPs instead)

### Dispatch (Mobile Control)

- Extension of Computer Use to your phone
- Claude can open apps, tap buttons, read screens on your mobile device
- Good for: quick mobile-only tasks you describe verbally
- Same reliability caveats as desktop Computer Use

### Claude Projects (Persistent Memory)

- Each project has custom instructions that load into every conversation
- Attach reference files (brand guides, code samples, past work)
- The LinkedIn growth hack: download your LinkedIn post archive CSV, attach it to a project, and Claude learns your exact writing voice for future posts
- Use projects for recurring workflows: "Client A Communications", "Weekly Reporting", "Content Creation"

### Presentations with Krea AI

- Feed Claude your notes or bullet points
- Claude structures them into slides
- Uses Krea AI API to generate relevant images for each slide
- Outputs a complete branded deck
- Key insight: provide your brand colors, fonts, and logo upfront in the project instructions

### Email Triage

- Connect Gmail MCP
- Claude reads all unread emails
- Categorizes them: urgent / needs response / FYI / spam
- Drafts responses for the "needs response" category
- You review and send (Claude never sends without approval)
- Schedule twice daily: 9am (morning catch-up) and 5pm (end-of-day clear)

### Analytics Dashboards

- Connect all your data sources via MCPs (Stripe, Supabase, Google Sheets, etc.)
- Tell Claude what metrics you want to see
- Claude pulls live data, builds an interactive HTML dashboard
- Charts, tables, KPIs -- all in a single self-contained HTML file
- Refresh by re-running the command

---

## Pro Tips

1. **Start with MCPs.** Before any new workflow, check if an MCP server exists for that service. The MCP ecosystem is growing fast.

2. **Attach examples.** When setting up a project for content creation, attach 5-10 examples of your best work. Claude matches tone far better with real examples than with descriptions.

3. **Keep project instructions under 2,000 words.** Longer instructions waste context and reduce quality. Be precise about what matters.

4. **Use the morning brief as your daily launchpad.** It takes 30 seconds to run and gives you a full picture of your day before you start.

5. **Draft, never send.** Always have Claude create drafts, not send emails directly. Review is essential.

6. **Version your dashboards.** Save each dashboard run with a date suffix. This gives you historical snapshots for free.

7. **LinkedIn hack details.** Go to LinkedIn > Settings > Get a copy of your data > Posts. Download the CSV. Attach it to your "Content Creation" project. Claude now writes in your voice.

8. **Token budgeting.** A morning brief uses roughly 2,000-4,000 tokens. Email triage uses 3,000-8,000 depending on volume. Plan accordingly if you are on a limited plan.
