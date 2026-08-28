# Email Triage Command

Paste this into Claude Code to read, categorize, and draft responses to your unread emails.

---

## Command

```
Triage my unread emails. Follow these steps exactly:

STEP 1 -- FETCH
Use the Gmail MCP to search for all unread emails. Limit to the most recent 30.

STEP 2 -- CATEGORIZE
Read each email and assign it to exactly one category:

- URGENT: Time-sensitive, from known contacts, contains deadlines or blockers. Needs action within 2 hours.
- RESPOND: Requires a reply from me but is not time-critical. Questions, requests, proposals, invitations.
- DELEGATE: Someone else on my team should handle this. Note who and why.
- REVIEW: Requires me to read/review something (a document, a PR, an invoice) but no written reply needed.
- FYI: Informational only. Newsletters, notifications, automated alerts. No action needed.
- ARCHIVE: Spam, promotions, irrelevant. Should be archived immediately.

STEP 3 -- SUMMARIZE
Create a triage report with:
- Total unread count
- Count per category
- For each email in URGENT and RESPOND: sender, subject, one-line summary, and suggested action

STEP 4 -- DRAFT RESPONSES
For every email in the RESPOND category, draft a reply:
- Match my professional but friendly tone
- Be concise (under 150 words per reply)
- If I need more info to respond properly, draft a reply asking for clarification
- Create each draft using the Gmail MCP (gmail_create_draft) as a reply to the original message

STEP 5 -- REPORT
Output the full triage report to the terminal. Format:

### Email Triage -- [DATE] [TIME]

**Total unread:** X
| Category | Count |
|----------|-------|
| Urgent   | X     |
| Respond  | X     |
| Delegate | X     |
| Review   | X     |
| FYI      | X     |
| Archive  | X     |

**Urgent:**
- [Sender] -- [Subject] -- [Summary] -- Action: [what to do]

**Respond (drafts created):**
- [Sender] -- [Subject] -- [Draft summary]

**Delegate:**
- [Sender] -- [Subject] -- Delegate to: [person] -- Reason: [why]

**Review:**
- [Sender] -- [Subject] -- [What to review]

Save this report to: ./triage/email-triage-YYYY-MM-DD-HHMM.md
```

---

## Scheduling

Run this command twice daily for optimal inbox management:

| Run | Time | Purpose |
|-----|------|---------|
| Morning | 9:00 AM | Catch up on overnight emails, plan responses |
| Evening | 5:00 PM | Clear the day's accumulation, prep for tomorrow |

For automated scheduling:

```
/schedule "Email Triage AM" --cron "0 9 * * 1-5" --prompt "Triage my unread emails..."
/schedule "Email Triage PM" --cron "0 17 * * 1-5" --prompt "Triage my unread emails..."
```

## Tone Customization

Add these lines to the command to adjust draft tone:

**More formal:**
```
When drafting replies, use a formal business tone. No contractions, no casual language.
```

**More casual:**
```
When drafting replies, keep it casual and conversational. Use first names, contractions are fine.
```

**Match my voice:**
```
When drafting replies, match the tone from my sent emails. Check my Gmail sent folder for the 5 most recent sent emails and mirror that style.
```

## Safety Rules

- Claude creates drafts only. It never sends emails.
- You review every draft before sending.
- Sensitive topics (legal, HR, financial) get flagged for manual handling instead of auto-drafting.
- If an email is ambiguous, Claude asks you before categorizing.

## Token Usage

- 30 emails: approximately 4,000-6,000 tokens
- 50 emails: approximately 6,000-8,000 tokens
- Reduce by lowering the email limit or skipping draft generation for FYI/Archive categories
