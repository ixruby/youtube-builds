# Setting Up AI Meeting Assistants: Otter.ai and Granola

> How to set up automatic meeting transcription, summaries, and action item extraction so you never take notes manually again.

---

## Which Tool to Choose

| Feature | Otter.ai | Granola |
|---------|----------|---------|
| **How it works** | Joins meetings as a bot participant | Runs locally in background |
| **Visibility** | Others see "Otter.ai" join the call | Invisible to other participants |
| **Transcription** | Real-time, cloud-based | Local processing |
| **Speaker ID** | Yes, automatic | Yes |
| **AI Summary** | Yes, built-in | Yes, built-in |
| **Action Items** | Auto-extracted | Auto-extracted |
| **Integrations** | Notion, Slack, Salesforce, HubSpot | Export to Notion, email |
| **Best for** | Teams, client calls, formal meetings | Solo use, discreet note-taking |
| **Privacy** | Cloud-processed | Local-first |
| **Price** | Free (limited) / $17/mo Pro | Free (limited) / $10/mo Pro |

**Recommendation:**
- Use **Otter.ai** if you want the most integrations and don't mind the bot joining
- Use **Granola** if you want privacy and invisible operation

---

## Otter.ai Setup

### Step 1: Create Account
1. Go to otter.ai and sign up
2. Choose Pro plan ($17/mo) for full features
3. Complete onboarding

### Step 2: Connect Calendar
1. Go to **Settings** > **Calendar**
2. Connect Google Calendar or Outlook
3. Enable "Auto-join meetings"
4. Configure which meetings to auto-join:
   - All meetings (recommended to start)
   - Only meetings with external participants
   - Only meetings you organize
   - Manual selection

### Step 3: Configure Meeting Settings
1. **Settings** > **Meeting**
2. Enable:
   - [x] Auto-transcribe
   - [x] Speaker identification
   - [x] Auto-generate summary
   - [x] Extract action items
   - [x] Highlight key moments
3. Set summary format:
   - Brief (3-5 bullet points)
   - Detailed (full summary with sections)
   - Custom template

### Step 4: Set Up Integrations

#### Connect to Notion
1. **Settings** > **Integrations** > **Notion**
2. Authorize Notion access
3. Select the database for meeting notes
4. Map fields:
   - Title --> Meeting title
   - Date --> Meeting date
   - Participants --> Attendees
   - Summary --> AI Summary
   - Transcript --> Full transcript
   - Action Items --> Related tasks

#### Connect to Slack
1. **Settings** > **Integrations** > **Slack**
2. Authorize Slack access
3. Configure:
   - Send summary to a specific channel after each meeting
   - Or DM the organizer
   - Include: summary, action items, transcript link

### Step 5: Test It
1. Schedule a test meeting with yourself or a colleague
2. Verify Otter joins automatically
3. Speak for 2-3 minutes with clear, varied content
4. Check the transcript quality
5. Review the auto-generated summary
6. Verify action items were extracted
7. Check that Notion/Slack received the output

---

## Granola Setup

### Step 1: Download and Install
1. Go to granola.ai and download
2. Install the desktop app (Mac or Windows)
3. Create account or sign in
4. Grant microphone and screen permissions

### Step 2: Configure Settings
1. Open Granola preferences
2. Set:
   - Auto-start with meetings: ON
   - Transcription language: English
   - Summary style: Your preference
   - Storage location: Default or custom

### Step 3: How to Use
1. **Before a meeting:** Granola detects when a video call starts
2. **During the meeting:** It runs silently in the background
   - You can type your own notes alongside the transcript
   - Highlight key moments manually if desired
3. **After the meeting:** Granola generates:
   - Full transcript
   - AI summary
   - Action items
   - Your manual notes integrated with transcript

### Step 4: Export to Notion
1. After a meeting, open the Granola note
2. Click **Export** > **Notion**
3. Select your meeting notes database
4. Or set up automatic export in preferences

### Step 5: Automation via Zapier
Since Granola's direct integrations are limited, use Zapier:
1. Export Granola notes to a Google Doc or email
2. Use Zapier to detect the new doc/email
3. Route to Notion, Slack, or other tools

---

## Notion Meeting Notes Database Setup

Create this database to receive notes from either tool.

### Properties (Columns)

| Property | Type | Purpose |
|----------|------|---------|
| Meeting Title | Title | Name of the meeting |
| Date | Date | When the meeting occurred |
| Attendees | Multi-select | Who was in the meeting |
| Project | Relation | Link to Projects database |
| Summary | Rich text | AI-generated summary |
| Action Items | Rich text | Extracted action items |
| Transcript | Rich text | Full transcript (toggle block) |
| Recording Link | URL | Link to recording if available |
| Follow-up Date | Date | When to follow up |
| Status | Select | New / Reviewed / Archived |
| Tags | Multi-select | Topic tags |

### Views

1. **All Meetings** -- Table view, sorted by date (newest first)
2. **This Week** -- Table view, filtered to current week
3. **By Project** -- Board view, grouped by Project relation
4. **Action Items** -- Table view, filtered to items with unresolved action items
5. **Calendar** -- Calendar view by date

### Template: Meeting Notes

```
## Meeting: {Title}
**Date:** {Date}
**Attendees:** {Attendees}
**Project:** {Project}

---

## Summary
{AI-generated summary appears here}

## Key Decisions
-

## Action Items
- [ ] {Action item 1} -- @{Person} -- Due: {Date}
- [ ] {Action item 2} -- @{Person} -- Due: {Date}

## Notes
{Additional manual notes}

## Transcript
{Toggle block with full transcript}
```

---

## Automation: Meeting Notes to Tasks

Use Zapier/n8n to automatically create tasks from meeting action items.

### Zapier Recipe

```
Trigger: New Notion page in Meeting Notes database

Step 1: Filter
  - Only continue if "Action Items" is not empty

Step 2: ChatGPT
  - Prompt: "Extract each action item from this text as a JSON array.
    For each item, include: task, assignee, deadline, priority.
    Text: {action_items_field}"

Step 3: Loop (for each action item)
  - Create Notion page in Tasks database:
    - Title: {task}
    - Assignee: {assignee}
    - Due Date: {deadline}
    - Priority: {priority}
    - Source: Link to meeting notes page
    - Status: "To Do"

Step 4: Send Slack message
  - Channel: #meeting-followups
  - Message:
    "Meeting: {meeting_title}
     {count} action items created:
     {task_list}
     Notes: {notion_url}"
```

---

## Best Practices

### Before Meetings
- [ ] Verify Otter/Granola is connected to your calendar
- [ ] Check that auto-join is enabled
- [ ] For important meetings, test the mic/audio setup

### During Meetings
- Let the AI handle transcription -- focus on the conversation
- If using Granola, type quick notes for key points you want highlighted
- Mention action items clearly: "The action item is..." helps AI extraction

### After Meetings
- Review the AI summary within 1 hour (while memory is fresh)
- Correct any transcription errors in key sections
- Verify action items are accurate and properly assigned
- Add any context the AI missed

### Weekly
- Review all meeting notes from the week
- Archive completed action items
- Identify patterns (recurring topics, decisions needed, blockers)

---

## Privacy Considerations

- **Always inform participants** that the meeting is being recorded/transcribed
- Most platforms show a recording indicator, but verbal disclosure is professional
- For client meetings, include a note in the calendar invite:
  ```
  Note: This meeting will be transcribed by AI for note-taking purposes.
  Let us know if you have any concerns.
  ```
- Review your company's policy on meeting recording
- Otter.ai stores transcripts in the cloud -- consider this for sensitive meetings
- Granola processes locally, which may be preferable for confidential discussions
