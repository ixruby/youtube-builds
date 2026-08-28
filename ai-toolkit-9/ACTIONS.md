# Actions: Setup Checklists and Automation Recipes

> Step-by-step setup for each of the 9 tools, plus automation recipes to connect them.

---

## Tool Setup Checklists

### 1. Thinking Partners

#### ChatGPT
- [ ] Create account at chat.openai.com
- [ ] Upgrade to Plus ($20/mo) for GPT-4o and advanced features
- [ ] Set up Custom Instructions (tell it your role, preferences, output style)
- [ ] Install the mobile app for on-the-go use
- [ ] Create GPTs for your most common tasks (email writer, code reviewer, etc.)
- [ ] Enable memory so it learns your preferences over time

#### Claude
- [ ] Create account at claude.ai
- [ ] Upgrade to Pro ($20/mo) for extended thinking and longer conversations
- [ ] Upload your most important documents to Projects for context
- [ ] Use for any task requiring deep analysis or long documents
- [ ] Install Claude Code CLI for development workflows

#### Gemini
- [ ] Access at gemini.google.com (free with Google account)
- [ ] Upgrade to Advanced ($20/mo) for Gemini Ultra
- [ ] Enable Google Workspace integration (Gmail, Docs, Drive, Calendar)
- [ ] Use for any task involving your Google ecosystem
- [ ] Try Gemini in Google Docs for in-document AI assistance

#### Perplexity
- [ ] Create account at perplexity.ai
- [ ] Upgrade to Pro ($20/mo) for unlimited Pro searches
- [ ] Set it as your default research tool
- [ ] Use for any question where you need cited sources
- [ ] Create Collections to organize research by topic

---

### 2. AI Browsers

#### Perplexity Comet
- [ ] Download from Perplexity (requires Pro subscription)
- [ ] Set up default browser preferences
- [ ] Try a delegation task: "Find me the cheapest flight to NYC next Friday"
- [ ] Set up common task templates

#### OpenAI Atlas
- [ ] Access through ChatGPT (requires Plus subscription)
- [ ] Try web research tasks
- [ ] Use for competitive analysis and market research

#### Google Auto Browse
- [ ] Access through Gemini Advanced
- [ ] Use for Google-ecosystem tasks (booking, scheduling, shopping)

---

### 3. Second Brain (Notion)

- [ ] Create account at notion.so
- [ ] Set up core databases:
  - [ ] **Projects** -- track all active projects
  - [ ] **Tasks** -- daily/weekly task management
  - [ ] **Meeting Notes** -- auto-populated by meeting tools
  - [ ] **Knowledge Base** -- articles, insights, learnings
  - [ ] **Contacts/CRM** -- people and relationships
  - [ ] **Content Calendar** -- planned content across platforms
- [ ] Create templates for recurring items (meeting notes, project briefs, weekly reviews)
- [ ] Set up Notion API integration (for Zapier/n8n connections)
- [ ] Install mobile app for capture on the go
- [ ] Create a dashboard page as your daily command center

---

### 4. Automation Glue (Zapier/n8n)

#### Zapier
- [ ] Create account at zapier.com
- [ ] Start with free tier (100 tasks/month)
- [ ] Connect your core accounts: Gmail, Notion, Slack, Google Calendar
- [ ] Build your first Zap (see recipes below)
- [ ] Upgrade to Starter ($19.99/mo) when you hit limits

#### n8n (Alternative -- Self-Hosted)
- [ ] Install via Docker: `docker run -d --name n8n -p 5678:5678 n8nio/n8n`
- [ ] Or use n8n Cloud at n8n.io
- [ ] Connect the same core accounts
- [ ] Build your first workflow
- [ ] Advantage: no task limits when self-hosted

---

### 5. Meeting Double

#### Otter.ai
- [ ] Create account at otter.ai
- [ ] Connect to Google Calendar or Outlook
- [ ] Enable auto-join for all meetings
- [ ] Set up Notion integration (or use Zapier to bridge)
- [ ] Configure summary preferences (length, format, action items)

#### Granola
- [ ] Download from granola.ai
- [ ] Runs locally -- minimal setup
- [ ] Works in the background during any meeting
- [ ] Export notes to Notion manually or via automation

#### Fireflies
- [ ] Create account at fireflies.ai
- [ ] Connect calendar
- [ ] Enable auto-join
- [ ] Set up CRM integration if applicable
- [ ] Configure action item extraction

---

### 6. Presentation Designer

#### Gamma
- [ ] Create account at gamma.app
- [ ] Try: paste meeting notes and generate a deck
- [ ] Customize brand colors and fonts
- [ ] Export as PDF, PPTX, or share as web link
- [ ] Set up templates for recurring presentation types

#### Chronicle
- [ ] Create account at chroniclehq.com
- [ ] Best for data-heavy presentations
- [ ] Import data sources for auto-updating charts

#### Genpark
- [ ] Access at genpark.ai
- [ ] Quick generation for brainstorming decks
- [ ] Good for first drafts

---

### 7. App Builder

#### Replit
- [ ] Create account at replit.com
- [ ] Try: describe an app in plain English and let AI build it
- [ ] Deploy directly from Replit (included hosting)
- [ ] Use for full-stack applications

#### Lovable
- [ ] Create account at lovable.dev
- [ ] Best for beautiful UI-focused apps
- [ ] Describe your app and iterate with AI
- [ ] Export code or deploy directly

#### Emergent
- [ ] Access at emergent.sh
- [ ] Best for complex, multi-feature applications
- [ ] AI-native development environment

---

### 8. Voice on Demand (ElevenLabs)

- [ ] Create account at elevenlabs.io
- [ ] Clone your voice (requires ~1 minute of audio)
- [ ] Test text-to-speech with your cloned voice
- [ ] Explore Voice Agents for customer support
- [ ] Set up API access for automation integration
- [ ] See [tools/voice-agent-setup.md](tools/voice-agent-setup.md) for detailed agent guide

---

### 9. Creative Team

#### NanoBanana
- [ ] Access at nanobanana.com
- [ ] Upload brand assets (logo, colors, fonts)
- [ ] Generate thumbnails for YouTube/social
- [ ] Create marketing graphics on demand

#### HeyGen
- [ ] Create account at heygen.com
- [ ] Create your AI avatar (upload a video of yourself)
- [ ] Test video generation with a short script
- [ ] Set up for multi-language video translation
- [ ] Use for course content, social clips, marketing

---

## Quick-Start Automation Recipes

These are your first 5 automations to set up. See [automations/zapier-recipes.md](automations/zapier-recipes.md) for the full list of 10.

### Recipe 1: Meeting Notes to Notion
```
Trigger: Otter.ai meeting ends
Action 1: Create Notion page in Meeting Notes database
Action 2: Add transcript and summary
Action 3: Extract action items as sub-tasks
```

### Recipe 2: New Lead to Pipeline
```
Trigger: Form submission (Typeform/Google Forms)
Action 1: Add to Notion CRM database
Action 2: Send welcome email via Gmail
Action 3: Create Slack notification
```

### Recipe 3: Content Publishing Pipeline
```
Trigger: Blog post published (WordPress/Ghost)
Action 1: Generate social posts with ChatGPT
Action 2: Schedule to Twitter, LinkedIn, Facebook
Action 3: Update Notion content calendar
```

### Recipe 4: Weekly Digest
```
Trigger: Every Monday at 8 AM
Action 1: Pull completed tasks from Notion
Action 2: Compile into weekly summary
Action 3: Email to self/team
```

### Recipe 5: Invoice Tracking
```
Trigger: Stripe payment received
Action 1: Update Google Sheet
Action 2: Send Slack notification
Action 3: Update Notion client record
```

---

## Priority Order

If you're starting from zero, set things up in this order:

1. **Notion** (foundation -- everything else connects here)
2. **One Thinking Partner** (ChatGPT or Claude -- pick your favorite)
3. **Zapier** (connect Notion to everything)
4. **Meeting tool** (Otter or Granola -- immediate time savings)
5. **Everything else** (add as needed based on your workflow)

---

## Monthly Costs (Approximate)

| Tool | Free Tier | Paid Tier |
|------|-----------|-----------|
| ChatGPT | Yes (GPT-3.5) | $20/mo (Plus) |
| Claude | Yes (limited) | $20/mo (Pro) |
| Gemini | Yes (basic) | $20/mo (Advanced) |
| Perplexity | Yes (limited) | $20/mo (Pro) |
| Notion | Yes (personal) | $10/mo (Plus) |
| Zapier | Yes (100 tasks) | $20/mo (Starter) |
| Otter.ai | Yes (limited) | $17/mo (Pro) |
| Gamma | Yes (limited) | $10/mo (Plus) |
| ElevenLabs | Yes (limited) | $5/mo (Starter) |
| HeyGen | Yes (limited) | $24/mo (Creator) |

**Minimum viable stack:** Notion (free) + ChatGPT (free) + Zapier (free) = **$0/mo**
**Recommended stack:** Notion + ChatGPT Plus + Zapier Starter + Otter Pro = **~$67/mo**
**Full stack:** All tools at paid tiers = **~$166/mo**
