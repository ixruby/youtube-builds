# System Map: How All 9 AI Tools Connect

> Visual diagram of the complete AI toolkit and how data flows between tools.

---

## Full System Architecture

```
+===========================================================================+
|                        YOUR AI TOOLKIT SYSTEM                             |
+===========================================================================+

  LAYER 1: INPUT (Capture & Generate)
  ====================================

  +---------------------+    +---------------------+    +------------------+
  |  1. THINKING        |    |  2. AI BROWSERS     |    |  5. MEETING      |
  |     PARTNERS        |    |                     |    |     DOUBLE       |
  |                     |    |  - Perplexity Comet |    |                  |
  |  - ChatGPT          |    |  - OpenAI Atlas     |    |  - Otter.ai      |
  |  - Claude           |    |  - Google Auto      |    |  - Granola       |
  |  - Gemini           |    |    Browse           |    |  - Fireflies     |
  |  - Perplexity       |    |                     |    |                  |
  +--------+------------+    +--------+------------+    +--------+---------+
           |                          |                          |
           |   Ideas, Analysis,       |   Web Data,              |  Transcripts,
           |   Content Drafts         |   Research               |  Summaries,
           |                          |   Results                |  Action Items
           v                          v                          v
  =========================================================================
  ||                                                                     ||
  ||  LAYER 2: PROCESS (Organize, Route, Automate)                       ||
  ||                                                                     ||
  ||  +---------------------------------------------------------------+  ||
  ||  |                                                               |  ||
  ||  |                  3. SECOND BRAIN (NOTION)                     |  ||
  ||  |                     Central Hub                               |  ||
  ||  |                                                               |  ||
  ||  |   +-------------+  +----------+  +------------+  +---------+ |  ||
  ||  |   | Projects DB |  | Tasks DB |  | Meeting    |  | Content | |  ||
  ||  |   |             |  |          |  | Notes DB   |  | Cal DB  | |  ||
  ||  |   +-------------+  +----------+  +------------+  +---------+ |  ||
  ||  |   +-------------+  +----------+  +------------+              |  ||
  ||  |   | Knowledge   |  | CRM /    |  | Ideas /    |              |  ||
  ||  |   | Base        |  | Contacts |  | Inbox      |              |  ||
  ||  |   +-------------+  +----------+  +------------+              |  ||
  ||  |                                                               |  ||
  ||  +------------------------------+--------------------------------+  ||
  ||                                 |                                   ||
  ||                                 v                                   ||
  ||  +---------------------------------------------------------------+  ||
  ||  |                                                               |  ||
  ||  |               4. AUTOMATION GLUE (ZAPIER / N8N)               |  ||
  ||  |                    The Nervous System                         |  ||
  ||  |                                                               |  ||
  ||  |   Routes data between ALL tools automatically                 |  ||
  ||  |   Triggers workflows based on events                          |  ||
  ||  |   Eliminates manual copy-paste between apps                   |  ||
  ||  |                                                               |  ||
  ||  +----+----------+----------+----------+----------+--------------+  ||
  ||       |          |          |          |          |                  ||
  =========|==========|==========|==========|==========|==================
           |          |          |          |          |
           v          v          v          v          v

  LAYER 3: OUTPUT (Create & Deliver)
  ====================================

  +-----------+  +-----------+  +-----------+  +-----------+  +-----------+
  |  6. PRES  |  |  7. APP   |  |  8. VOICE |  |  9. CREATIVE           |
  |  DESIGNER |  |  BUILDER  |  |  ON       |  |     TEAM               |
  |           |  |           |  |  DEMAND   |  |                        |
  |  - Gamma  |  |  - Replit |  |           |  |  - NanoBanana          |
  |  - Chron. |  |  - Lovable|  |  - Eleven |  |    (images)            |
  |  - Genpark|  |  - Emerg. |  |    Labs   |  |  - HeyGen              |
  |           |  |           |  |           |  |    (videos)            |
  +-----------+  +-----------+  +-----------+  +------------------------+
       |              |              |              |
       v              v              v              v
  +-----------------------------------------------------------------+
  |                    FINAL OUTPUTS                                 |
  |                                                                  |
  |  Slide Decks  |  Web Apps   |  Voice Agents  |  Thumbnails      |
  |  Reports      |  Dashboards |  Narration     |  Social Graphics |
  |  Proposals    |  Tools      |  Audio Content |  Video Content   |
  +-----------------------------------------------------------------+
```

---

## Data Flow Examples

### Flow 1: Meeting to Action
```
Meeting happens
       |
       v
Otter.ai (transcribes + summarizes)
       |
       v
Zapier (triggers on meeting end)
       |
       +---> Notion (creates meeting note page)
       |        |
       |        +---> Extracts action items as tasks
       |        +---> Tags relevant project
       |
       +---> Slack (posts summary to team channel)
       |
       +---> Gmail (sends follow-up to attendees)
```

### Flow 2: Content Creation Pipeline
```
Idea in Notion
       |
       v
ChatGPT/Claude (drafts blog post)
       |
       v
Notion (stores final draft)
       |
       v
Zapier (triggers on "Published" status)
       |
       +---> WordPress (publishes blog)
       |
       +---> ChatGPT (generates social captions)
       |        |
       |        +---> Twitter (auto-posts)
       |        +---> LinkedIn (auto-posts)
       |
       +---> NanoBanana (generates featured image)
       |
       +---> ElevenLabs (narrates as audio version)
       |
       +---> HeyGen (creates video summary)
```

### Flow 3: Client Onboarding
```
New client signs contract
       |
       v
Form submission / Stripe payment
       |
       v
Zapier (triggers workflow)
       |
       +---> Notion (creates client record in CRM)
       |        |
       |        +---> Project page auto-created
       |        +---> Onboarding checklist added
       |
       +---> Gmail (sends welcome email sequence)
       |
       +---> Google Calendar (books kickoff meeting)
       |
       +---> Slack (notifies team)
       |
       +---> Lovable/Replit (if client portal needed)
```

### Flow 4: Research to Presentation
```
Research question
       |
       v
Perplexity (finds sourced answers)
       |
       v
Notion (stores research in Knowledge Base)
       |
       v
Claude (synthesizes into key insights)
       |
       v
Gamma (generates slide deck)
       |
       v
ElevenLabs (narrates presentation)
       |
       v
Ready to present or share
```

### Flow 5: Voice Agent Customer Support
```
Customer calls your business number
       |
       v
ElevenLabs Voice Agent (answers with cloned voice)
       |
       +---> Handles common questions from knowledge base
       |
       +---> If complex: schedules callback via Google Calendar
       |
       +---> Logs interaction to Notion CRM
       |
       v
Zapier (triggers on new interaction)
       |
       +---> Slack (notifies team of important calls)
       +---> Gmail (sends follow-up email to customer)
```

---

## Tool-to-Tool Connection Matrix

Which tools directly connect to which:

```
                 Chat  Clau  Gemi  Perp  Comet Atlas Auto  Noti  Zapi  Otte  Gran  Fire  Gamm  Chro  Genp  Repl  Lova  Emer  11La  Nano  HeyG
                 GPT   de    ni    lex               Brw   on    er    r     ola   flie  a     n           t     ble   gent  bs    Ban   en
ChatGPT           -     .     .     .     .     .     .     Z     Z     .     .     .     .     .     .     .     .     .     Z     .     .
Claude            .     -     .     .     .     .     .     Z     Z     .     .     .     .     .     .     .     .     .     Z     .     .
Gemini            .     .     -     .     .     .     .     Z     Z     .     .     .     .     .     .     .     .     .     Z     .     .
Perplexity        .     .     .     -     D     .     .     Z     Z     .     .     .     .     .     .     .     .     .     .     .     .
Notion            Z     Z     Z     Z     .     .     .     -     D     Z     Z     Z     Z     .     .     .     .     .     Z     .     .
Zapier/n8n        Z     Z     Z     Z     .     .     .     D     -     D     .     D     Z     .     .     .     .     .     Z     .     .
Otter.ai          .     .     .     .     .     .     .     Z     D     -     .     .     .     .     .     .     .     .     .     .     .
Gamma             .     .     .     .     .     .     .     Z     Z     .     .     .     -     .     .     .     .     .     .     .     .
ElevenLabs        Z     Z     .     .     .     .     .     Z     Z     .     .     .     .     .     .     .     .     .     -     .     .
HeyGen            .     .     .     .     .     .     .     .     Z     .     .     .     .     .     .     .     .     .     .     .     -

D = Direct integration    Z = Via Zapier/n8n    . = No direct connection needed
```

---

## The Hub-and-Spoke Model

```
                    +----------+
                    |  Gamma   |
                    +----+-----+
                         |
+----------+        +----+-----+        +-----------+
|  Otter   +------->+          +------->+ ElevenLabs|
+----------+        |          |        +-----------+
                    |  NOTION  |
+----------+        |   +      |        +-----------+
| ChatGPT  +------->+ ZAPIER  +------->+  HeyGen   |
| Claude   |        |  (HUB)  |        +-----------+
| Gemini   |        |          |
| Perplexity------->+          +------->+-----------+
+----------+        |          |        | Replit /  |
                    +----+-----+        | Lovable   |
                         |              +-----------+
                    +----+-----+
                    | NanoBanana|
                    +----------+

      Everything flows through the hub.
      Notion stores. Zapier routes.
```
