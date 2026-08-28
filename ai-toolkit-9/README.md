# 9 AI Tools That Actually Matter (And How to Connect Them)

> Based on the video by Amrit -- the key insight is that **systems beat individual tools**. One connected workflow outperforms ten disconnected apps.

---

## The 9 Tools

### 1. Thinking Partners (The Brains)

Your AI conversation layer. Each model has a specialty:

| Tool | Strength | Best For |
|------|----------|----------|
| **ChatGPT** | Swiss army knife | General tasks, coding, writing, brainstorming |
| **Claude** | Deep thinker | Long documents, nuanced analysis, complex reasoning |
| **Gemini** | Google-native | Tasks involving Google Workspace, YouTube, Search |
| **Perplexity** | Research with sources | Fact-checking, research papers, cited answers |

**How to use them together:** Don't pick one. Use ChatGPT for quick tasks, Claude for deep work, Gemini when you need Google integration, and Perplexity when you need sourced research.

---

### 2. AI Browsers (The Hands)

These browse the web autonomously on your behalf:

| Tool | What It Does |
|------|-------------|
| **Perplexity Comet** | AI-powered browser that researches and acts for you |
| **OpenAI Atlas** | Autonomous web agent from OpenAI |
| **Google Auto Browse** | Google's browser automation agent |

**Use case:** "Book me a flight to NYC under $300" -- the AI browser goes and does it. Researches, compares, fills forms.

---

### 3. Second Brain (The Memory)

**Notion** serves as your central hub where everything converges:

- Meeting notes land here automatically
- Project databases track all work
- Knowledge base stores research
- Task lists drive daily action
- Templates standardize workflows

**Why Notion:** It's the single source of truth. Every other tool either reads from or writes to Notion.

---

### 4. Automation Glue (The Nervous System)

**Zapier** and **n8n** connect all 9 tools into automated workflows:

| Platform | Best For |
|----------|----------|
| **Zapier** | No-code, 6000+ integrations, quick setup |
| **n8n** | Self-hosted, more powerful, free tier, developer-friendly |

**Examples:**
- New meeting notes --> auto-create Notion tasks
- New blog post --> auto-generate social media posts
- New lead --> auto-add to CRM + send welcome email

---

### 5. Meeting Double (The Assistant)

AI that attends meetings for you (or with you):

| Tool | Specialty |
|------|-----------|
| **Otter.ai** | Real-time transcription, speaker identification, auto-summary |
| **Granola** | Minimalist meeting notes, works in background |
| **Fireflies** | Meeting intelligence, CRM integration, action items |

**Output:** Transcripts, summaries, action items, key decisions -- all pushed to Notion automatically.

---

### 6. Presentation Designer (The Artist)

Turn bullet points into beautiful slides instantly:

| Tool | Strength |
|------|----------|
| **Gamma** | Best overall, AI-first, beautiful templates |
| **Chronicle** | Data-heavy presentations, charts |
| **Genpark** | Quick generation, good for brainstorming decks |

**Workflow:** Feed meeting notes or a brief --> get a polished deck in minutes, not hours.

---

### 7. App Builder (The Engineer)

Build working apps from descriptions, no traditional coding required:

| Tool | Best For |
|------|----------|
| **Replit** | Full-stack apps, deployment included, collaborative |
| **Lovable** | Beautiful UI, fast prototyping, component-based |
| **Emergent** | Complex apps, AI-native development |

**Use case:** "Build me a client portal with login, dashboard, and invoice tracking" --> working app in hours.

---

### 8. Voice on Demand (The Voice)

**ElevenLabs** handles everything voice:

- **Voice Cloning** -- Clone your voice for consistent content
- **Voice Agents** -- Build phone-based customer support bots
- **Narration** -- Auto-narrate blog posts, courses, documentation
- **Text-to-Speech** -- 29+ languages, natural-sounding output

**Business use:** Build a customer support voice agent that answers calls 24/7 using your knowledge base.

---

### 9. Creative Team (The Studio)

| Tool | What It Creates |
|------|----------------|
| **NanoBanana** | Thumbnails, social images, marketing graphics |
| **HeyGen** | Talking-head videos, video avatars, translations |

**Workflow:** Write a script with ChatGPT --> generate a talking-head video with HeyGen --> create a thumbnail with NanoBanana --> publish.

---

## How They Connect

The power is in the connections, not the individual tools:

```
Thinking Partners (ideas) --> Second Brain (store)
Meeting Double (capture) --> Second Brain (organize) --> Automation Glue (distribute)
Second Brain (brief) --> Presentation Designer (slides)
Second Brain (spec) --> App Builder (build)
Thinking Partners (script) --> Voice on Demand (narrate) + Creative Team (visuals)
Automation Glue ties EVERYTHING together
```

See [system-map.md](system-map.md) for the full visual diagram.

---

## Quick Start

1. **Week 1:** Set up Notion as your second brain
2. **Week 2:** Pick one thinking partner (start with ChatGPT or Claude)
3. **Week 3:** Add Zapier and connect your first automation
4. **Week 4:** Layer on meeting tools, voice, or creative as needed

> "Don't try to use all 9 at once. Start with one, master it, then connect the next."

---

## File Structure

```
ai-toolkit-9/
  README.md                          -- This file (overview of all 9 tools)
  KNOWLEDGE.md                       -- Key insights and mental models
  ACTIONS.md                         -- Setup checklists and automation recipes
  system-map.md                      -- ASCII diagram of how tools connect
  automations/
    zapier-recipes.md                -- 10 ready-to-use automation recipes
  tools/
    voice-agent-setup.md             -- ElevenLabs voice agent guide
    meeting-assistant-setup.md       -- Otter/Granola setup guide
    presentation-workflow.md         -- Gamma slide deck workflow
    app-builder-guide.md             -- Lovable/Replit app building guide
```
