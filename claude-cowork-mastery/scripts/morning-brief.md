# Morning Brief Command

Paste this entire block into Claude Code to generate your daily morning brief.

---

## Command

```
Generate my morning brief for today. Follow these steps exactly:

1. CALENDAR: Use the Google Calendar MCP to fetch all events for today and tomorrow. List them in chronological order with time, title, and location. Flag any conflicts.

2. EMAIL SUMMARY: Use the Gmail MCP to fetch unread emails from the last 12 hours. Group them:
   - URGENT (from known contacts, contains words like "urgent", "asap", "deadline", "blocker")
   - NEEDS RESPONSE (questions directed at me, requests, invitations)
   - FYI (newsletters, notifications, automated alerts)
   - Count for each category. List the urgent ones with sender and subject line.

3. WEATHER: Use Playwright MCP to check weather for [YOUR_CITY]. Get today's high/low, conditions, and any alerts. Keep it to 2 lines.

4. NEWS: Use Playwright MCP to check headlines from Hacker News (news.ycombinator.com). List the top 5 stories with titles only.

5. MOTIVATIONAL QUOTE: Pick a short quote relevant to productivity, focus, or entrepreneurship. Different one each day.

6. TODAY'S FOCUS: Based on my calendar and emails, suggest my top 3 priorities for the day.

Format the output as a clean, scannable brief. Use headers and bullet points. Keep the total under 400 words.

Save the output to: ./briefs/morning-brief-YYYY-MM-DD.md (using today's date)
```

---

## Customization

Replace these placeholders before first use:

| Placeholder | Replace With | Example |
|-------------|-------------|---------|
| `[YOUR_CITY]` | Your city name | `Austin, TX` |

## Optional Additions

Add any of these lines to the command to expand the brief:

- `Check my Stripe MCP for revenue in the last 24 hours. Show total and transaction count.`
- `Check my Supabase MCP for new user signups in the last 24 hours.`
- `Check my Slack MCP for unread messages in my top 3 channels.`
- `List any GitHub notifications or PR reviews waiting for me.`

## Scheduling

Run this command every morning at your start-of-day. Token cost is approximately 2,000-4,000 tokens per run depending on email volume and additions.

For automated scheduling with Claude Code:

```
/schedule "Morning Brief" --cron "0 8 * * 1-5" --prompt "Generate my morning brief for today..."
```

This runs Monday through Friday at 8:00 AM.

## Output Example

```markdown
# Morning Brief -- April 7, 2026

## Calendar
- 9:00 AM -- Team standup (Zoom)
- 11:00 AM -- Client call with Acme Corp (Google Meet)
- 2:00 PM -- Deep work block (no meetings)
- Tomorrow: 10:00 AM -- Quarterly review

## Emails (last 12 hours)
- URGENT (1): John Smith -- "Need approval by noon"
- NEEDS RESPONSE (4): 2 client questions, 1 invoice query, 1 meeting reschedule
- FYI (12): newsletters, GitHub notifications, marketing updates

## Weather -- Austin, TX
72F / 58F, Partly cloudy. No alerts.

## Top Headlines
1. Show HN: Open-source alternative to Notion with AI
2. Google announces new Gemini model updates
3. YC W26 batch: the standout companies
4. The case for boring technology in 2026
5. PostgreSQL 18 released with major performance gains

## Quote
"The secret of getting ahead is getting started." -- Mark Twain

## Today's Focus
1. Approve John's request before noon (urgent)
2. Prepare for the Acme Corp client call at 11 AM
3. Use the 2 PM deep work block for the quarterly review deck
```
