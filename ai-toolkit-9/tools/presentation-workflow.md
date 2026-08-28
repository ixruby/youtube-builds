# Presentation Workflow: Instant Slide Decks with Gamma

> How to go from rough notes to polished presentation in minutes using Gamma and the AI toolkit.

---

## Overview

Traditional presentation workflow: 4-8 hours
- Research --> Outline --> Write slides --> Design --> Iterate --> Final

AI-powered workflow: 15-30 minutes
- Feed context --> Generate --> Review --> Adjust --> Done

---

## Tool Comparison

| Tool | Best For | Price |
|------|----------|-------|
| **Gamma** | All-purpose, best AI generation, beautiful defaults | Free / $10/mo Plus |
| **Chronicle** | Data-heavy decks, chart-focused presentations | Free / $10/mo Pro |
| **Genpark** | Quick brainstorming decks, rough first drafts | Free |

**Recommendation:** Start with Gamma. It covers 90% of use cases.

---

## Gamma Setup

### Step 1: Create Account
1. Go to gamma.app
2. Sign up (free tier gives you 400 AI credits)
3. Explore the template gallery for inspiration

### Step 2: Configure Brand Kit (Plus plan)
1. Go to **Settings** > **Brand Kit**
2. Upload your logo
3. Set brand colors:
   - Primary color
   - Secondary color
   - Accent color
   - Background color
4. Set fonts:
   - Heading font
   - Body font
5. This ensures every generated deck matches your brand

---

## Workflow 1: Meeting Notes to Slide Deck

**Scenario:** You just had a strategy meeting and need to present findings to stakeholders.

### Step 1: Get Meeting Notes
Your meeting tool (Otter/Granola) has already created notes in Notion.

### Step 2: Feed to Gamma
1. Open Gamma > **Create New** > **Presentation**
2. Choose **Paste in Content**
3. Paste your meeting summary and key decisions
4. Or use: **Generate** > describe what you want

### Step 3: Prompt Engineering for Better Decks

**Basic prompt:**
```
Create a presentation about our Q1 strategy review.
```

**Better prompt:**
```
Create a 10-slide executive presentation about our Q1 strategy review.

Audience: C-suite stakeholders
Tone: Professional, data-driven, confident
Key points:
- Revenue grew 23% QoQ
- Three new enterprise clients signed
- Product launch on track for May
- Two risks: hiring timeline and supply chain
- Next quarter focus: expand to European market

Include:
- Executive summary slide
- Revenue dashboard slide
- Client wins slide
- Product roadmap slide
- Risk assessment slide
- Next steps with owners and deadlines

Style: Clean, minimal, lots of white space
```

### Step 4: Review and Adjust
1. Review each slide
2. Click any element to edit text, images, or layout
3. Ask Gamma AI to:
   - "Make this slide more visual"
   - "Add a chart for the revenue data"
   - "Simplify this slide"
   - "Add speaker notes"

### Step 5: Export
- **Share link** (interactive web presentation)
- **Download PDF** (static, for email)
- **Download PPTX** (for further editing in PowerPoint)

---

## Workflow 2: Document to Presentation

**Scenario:** You have a long report and need a presentation version.

### Steps:
1. Open Gamma > **Import** > paste document text or upload file
2. Gamma auto-detects sections and converts to slides
3. Prompt: "Convert this document into a 12-slide presentation. Prioritize visual clarity over text density."
4. Review, adjust, export

---

## Workflow 3: Idea to Pitch Deck

**Scenario:** You have a startup idea and need a pitch deck.

### Prompt Template:
```
Create a pitch deck for an investor presentation.

Company: [Name]
Problem: [What problem you solve]
Solution: [Your product/service]
Market Size: [TAM/SAM/SOM]
Business Model: [How you make money]
Traction: [Current metrics]
Team: [Key people]
Ask: [What you're raising and what for]

Follow the standard pitch deck structure:
1. Title/Hook
2. Problem
3. Solution
4. Market Opportunity
5. Product Demo/Screenshots
6. Business Model
7. Traction/Metrics
8. Competition
9. Team
10. Financial Projections
11. The Ask
12. Contact/Thank You

Style: Modern, bold, startup-energy
```

---

## Workflow 4: Weekly Report to Slides

**Scenario:** Your automated weekly report (from Zapier Recipe 10) needs to become a deck.

### Automation Setup (Zapier):
```
Trigger: Weekly report email sent (from Recipe 10)

Step 1: Extract report content from email body

Step 2: Send to Gamma API
  - Template: "Weekly Report"
  - Content: {report_content}
  - Slides: 5 (summary, wins, metrics, issues, next week)

Step 3: Send Slack message with Gamma link
  - "Weekly report deck is ready: {gamma_url}"

Step 4: Update Notion
  - Add Gamma link to the weekly report page
```

---

## Workflow 5: Content Repurposing

**Scenario:** Turn a blog post into a presentation for LinkedIn or a webinar.

### Steps:
1. Copy blog post content
2. Gamma prompt:
   ```
   Turn this blog post into a 15-slide educational presentation.
   Audience: LinkedIn professionals
   Style: One key point per slide, visual-heavy, minimal text
   Include a title slide, agenda, and CTA at the end
   ```
3. Export as PDF for LinkedIn carousel
4. Or share the Gamma link for an interactive version

---

## Tips for Better AI Presentations

### Content Tips
1. **One idea per slide** -- don't overload
2. **Lead with the insight** -- not the data
3. **Use the "So What?" test** -- every slide should answer "why does this matter?"
4. **End with clear next steps** -- who does what by when

### Prompt Tips
1. **Specify audience** -- "for executives" vs "for engineers" produces very different decks
2. **Specify tone** -- "professional" vs "casual" vs "inspirational"
3. **Specify structure** -- give an outline or slide count
4. **Specify constraints** -- "max 5 bullet points per slide" or "include charts"
5. **Iterate** -- generate, review, give feedback, regenerate specific slides

### Design Tips
1. Use Gamma's built-in themes -- they're well-designed
2. Stick to your brand kit for consistency
3. Less text = more impact
4. Use images and icons to break up text
5. Maintain consistent formatting across slides

---

## Integration with Other Toolkit Tools

### Thinking Partners --> Gamma
```
Step 1: Use Claude/ChatGPT to outline your presentation
Step 2: Feed the outline to Gamma
Step 3: Result: structurally sound AND visually polished
```

### Meeting Notes --> Gamma
```
Step 1: Otter.ai captures meeting (auto)
Step 2: Notes flow to Notion (auto)
Step 3: Feed notes to Gamma (manual or automated)
Step 4: Presentation ready to share
```

### ElevenLabs --> Narrated Gamma Deck
```
Step 1: Generate deck in Gamma
Step 2: Write speaker notes for each slide
Step 3: Feed speaker notes to ElevenLabs
Step 4: Generate narration in your cloned voice
Step 5: Combine: self-running narrated presentation
```

### Full Pipeline (Automated)
```
Meeting happens
  --> Otter transcribes
    --> Notion stores notes
      --> Zapier triggers
        --> ChatGPT generates outline
          --> Gamma creates deck
            --> Slack posts the link
              --> Ready to present
```

---

## Gamma Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `/` | Open AI command menu |
| `Cmd/Ctrl + K` | Quick actions |
| `Cmd/Ctrl + Z` | Undo |
| `Cmd/Ctrl + Shift + Z` | Redo |
| `Tab` | Indent |
| `Shift + Tab` | Outdent |
| `Cmd/Ctrl + B` | Bold |
| `Cmd/Ctrl + I` | Italic |
