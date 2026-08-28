# 10 Ready-to-Use Automation Recipes (Zapier / n8n)

> Copy these recipes directly into Zapier or n8n. Each includes the trigger, actions, and configuration notes.

---

## Recipe 1: Form Submission --> Notion + Slack + Welcome Email

**Use case:** A potential client fills out your contact form. Automatically add them to your CRM, notify your team, and send a welcome email.

**Trigger:** New submission in Typeform / Google Forms / Tally

**Actions:**
1. **Create Notion database item** in your CRM/Contacts database
   - Map: Name, Email, Phone, Message, Source, Date
   - Set Status: "New Lead"
   - Set Priority based on form answers (if applicable)

2. **Send Slack message** to #new-leads channel
   ```
   New lead from {source}
   Name: {name}
   Email: {email}
   Message: {message}
   Notion link: {notion_url}
   ```

3. **Send Gmail** welcome email
   - To: {email}
   - Subject: "Thanks for reaching out, {first_name}!"
   - Body: Your welcome template with next steps
   - Attach: Company brochure or pricing PDF (optional)

**Configuration notes:**
- Add a Filter step after the trigger to skip test/spam submissions
- Use a Delay step (5 minutes) before the email so it doesn't feel instant/robotic
- Tag the Notion entry with the form source for tracking

---

## Recipe 2: YouTube Publish --> Twitter + LinkedIn + Facebook + Notion Update

**Use case:** You publish a new YouTube video. Automatically promote it on all social platforms and update your content calendar in Notion.

**Trigger:** New YouTube video published (YouTube API trigger)

**Actions:**
1. **Post to Twitter/X**
   ```
   New video: {title}

   {description_first_100_chars}...

   Watch here: {video_url}
   ```

2. **Post to LinkedIn**
   ```
   Just published: {title}

   {description_first_200_chars}...

   {video_url}

   #AI #Productivity #Tools
   ```

3. **Post to Facebook Page**
   - Message: Similar to LinkedIn format
   - Include video thumbnail as image

4. **Update Notion** content calendar
   - Find item matching video title
   - Set Status: "Published"
   - Add Published Date: {current_date}
   - Add Video URL: {video_url}
   - Add View Count field (update weekly via separate Zap)

**Configuration notes:**
- Use ChatGPT step to generate platform-specific captions from the video description
- Schedule social posts with Buffer/Hootsuite instead of posting immediately for optimal timing
- Add a step to create a NanoBanana thumbnail request if needed

---

## Recipe 3: Task Approval --> Assign + Deadline + Reminder

**Use case:** When a task is approved in your project management system, automatically assign it, set a deadline, and schedule reminders.

**Trigger:** Notion database item Status changed to "Approved"

**Actions:**
1. **Update Notion item**
   - Set Assignee: based on task category/department
   - Set Deadline: {approval_date + standard_lead_time}
   - Set Priority: based on project priority

2. **Send Slack DM** to assigned person
   ```
   You've been assigned: {task_name}
   Project: {project_name}
   Deadline: {deadline}
   Priority: {priority}
   Details: {notion_url}
   ```

3. **Create Google Calendar event** (deadline reminder)
   - Title: "DEADLINE: {task_name}"
   - Date: {deadline}
   - Attendee: {assignee_email}
   - Description: Link to Notion task

4. **Schedule Slack reminder** (2 days before deadline)
   ```
   Reminder: {task_name} is due in 2 days.
   Link: {notion_url}
   ```

**Configuration notes:**
- Set up different lead times based on task type (design = 5 days, development = 10 days, etc.)
- Add escalation: if deadline passes without completion, notify the project manager

---

## Recipe 4: New Client --> CRM + Onboarding Email + Calendar Event

**Use case:** When you sign a new client (Stripe payment or manual entry), automatically set up their entire onboarding.

**Trigger:** New Stripe payment / New row in Google Sheet / Notion status = "Signed"

**Actions:**
1. **Create Notion client record**
   - Name, Email, Package, Start Date, Payment Amount
   - Create linked Project page from template
   - Add Onboarding Checklist (from template)
   - Set Status: "Onboarding"

2. **Send onboarding email sequence** (via Gmail or Mailchimp)
   - Email 1 (Immediate): Welcome + what to expect
   - Email 2 (Day 2): Intake form link
   - Email 3 (Day 5): Resource access + next steps

3. **Create Google Calendar event** (kickoff meeting)
   - Title: "Kickoff: {client_name}"
   - Duration: 30 minutes
   - Attendee: {client_email}
   - Send calendar invite
   - Include Zoom/Google Meet link

4. **Send Slack notification** to #clients channel
   ```
   New client signed: {client_name}
   Package: {package}
   Value: ${amount}
   Kickoff: {meeting_date}
   ```

**Configuration notes:**
- Use Calendly instead of raw Google Calendar for self-scheduling
- Add a Delay between emails (use Zapier's built-in delay)
- Create a sub-Zap that runs the intake form responses back into the Notion client record

---

## Recipe 5: Invoice Paid --> Update Sheet + Slack Notification

**Use case:** When an invoice is paid, automatically update your financial tracking and notify the team.

**Trigger:** Stripe invoice.payment_succeeded / PayPal payment received

**Actions:**
1. **Add row to Google Sheet** (Financial Tracker)
   - Date, Client Name, Amount, Invoice ID, Payment Method
   - Auto-calculate running total with Sheet formulas

2. **Update Notion** client record
   - Set Invoice Status: "Paid"
   - Add Payment Date
   - Update Total Revenue field

3. **Send Slack message** to #revenue channel
   ```
   Payment received!
   Client: {client_name}
   Amount: ${amount}
   Invoice: #{invoice_number}
   Running total this month: ${month_total}
   ```

4. **Send Gmail** receipt/thank you
   - To: {client_email}
   - Subject: "Payment received - Thank you, {client_name}!"
   - Body: Receipt details + next invoice date if recurring

**Configuration notes:**
- Add a Google Sheets lookup step to calculate monthly/quarterly totals
- Use number formatting in Slack for clean currency display
- Set up a separate Zap for overdue invoices (payment NOT received after X days)

---

## Recipe 6: Daily Digest --> Compile From All Sources

**Use case:** Every morning, get a single digest email with everything you need to know.

**Trigger:** Schedule -- Every day at 7:00 AM

**Actions:**
1. **Query Notion** -- Get today's tasks
   - Filter: Due Date = Today, Status != Done
   - Sort by Priority

2. **Query Notion** -- Get today's meetings
   - Filter: Date = Today
   - Include: Title, Time, Attendees, Agenda link

3. **Query Gmail** -- Get unread important emails
   - Filter: Is:unread AND (is:important OR label:action-needed)
   - Get: Subject, From, Preview

4. **Compile with ChatGPT** (Formatter step)
   ```
   Create a morning briefing from this data:

   Tasks: {tasks}
   Meetings: {meetings}
   Emails: {emails}

   Format as a clean, scannable briefing.
   Highlight the top 3 priorities for today.
   ```

5. **Send Gmail** to yourself
   - Subject: "Daily Brief -- {date}"
   - Body: {compiled_briefing}

**Configuration notes:**
- Add weather and calendar travel time if useful
- Include a "wins from yesterday" section by querying completed tasks
- Send to Slack DM instead of (or in addition to) email

---

## Recipe 7: Lead Form --> Qualify + Auto-Reply + Add to Pipeline

**Use case:** A lead fills out your qualification form. Automatically score them, send a tailored response, and add to your sales pipeline.

**Trigger:** New Typeform / Google Form submission (qualification form)

**Actions:**
1. **Score the lead** (using Zapier Filter/Paths)
   - Budget >= $5000 AND Timeline <= 30 days = "Hot"
   - Budget >= $2000 AND Timeline <= 60 days = "Warm"
   - Everything else = "Cold"

2. **Create Notion database item** in Sales Pipeline
   - Name, Email, Company, Budget, Timeline, Score
   - Set Stage: "New Lead"
   - Set Score: {calculated_score}

3. **Send personalized email** (Path based on score)
   - **Hot leads:** "Let's schedule a call this week" + Calendly link
   - **Warm leads:** "Thanks for your interest" + case study PDF
   - **Cold leads:** "Thanks for reaching out" + resource links

4. **Send Slack notification** (only for Hot and Warm leads)
   ```
   {score} lead: {name} from {company}
   Budget: ${budget}
   Timeline: {timeline}
   Score: {score}
   Auto-reply sent: {email_type}
   ```

5. **Add to Google Calendar** reminder (Hot leads only)
   - "Follow up with {name}" -- 2 days from now

**Configuration notes:**
- Customize scoring criteria based on your business
- A/B test email templates by alternating between two versions
- Add a step to look up the company on LinkedIn for enrichment

---

## Recipe 8: Meeting Notes --> Action Items --> Notion Tasks

**Use case:** After every meeting, automatically extract action items and create individual tasks in Notion.

**Trigger:** New Otter.ai transcript / Fireflies summary available

**Actions:**
1. **Create Notion page** in Meeting Notes database
   - Title: {meeting_title} -- {date}
   - Attendees: {participants}
   - Full Transcript: {transcript}
   - Summary: {ai_summary}
   - Tags: auto-tag based on attendees/project

2. **Extract action items with ChatGPT**
   ```
   From this meeting summary, extract all action items.
   For each, identify:
   - Task description
   - Assigned to (if mentioned)
   - Deadline (if mentioned)
   - Priority (high/medium/low)

   Summary: {meeting_summary}
   ```

3. **Create Notion tasks** (one per action item)
   - For each action item from ChatGPT:
     - Title: {action_item}
     - Assignee: {person}
     - Deadline: {deadline_or_default_1_week}
     - Priority: {priority}
     - Related to: {meeting_notes_page}
     - Status: "To Do"

4. **Send Slack summary** to meeting channel/participants
   ```
   Meeting: {title}
   Action Items:
   {numbered_list_of_actions}
   Full notes: {notion_url}
   ```

**Configuration notes:**
- Use Otter's built-in action item detection as a fallback
- Set default deadlines based on meeting type (standup = 1 day, planning = 1 week)
- Create a sub-Zap for recurring meeting types with standardized templates

---

## Recipe 9: Blog Published --> Social Posts Generated + Scheduled

**Use case:** When you publish a blog post, automatically generate platform-specific social media posts and schedule them.

**Trigger:** New WordPress/Ghost/Webflow post published (or Notion status = "Published")

**Actions:**
1. **Generate social posts with ChatGPT**
   ```
   Create social media posts for each platform from this blog post:

   Title: {title}
   URL: {url}
   Content: {first_500_words}

   Generate:
   1. Twitter thread (5 tweets, first one is the hook)
   2. LinkedIn post (professional, 150 words)
   3. Instagram caption (casual, with emoji, 10 hashtags)
   4. Facebook post (conversational, 100 words)
   ```

2. **Schedule Twitter thread** via Buffer/Typefully
   - Post 1: Immediately
   - Posts 2-5: 5-minute intervals

3. **Schedule LinkedIn post** via Buffer
   - Schedule: Next business day at 9 AM

4. **Schedule Facebook post** via Buffer
   - Schedule: Same day at 12 PM

5. **Create NanoBanana request** (or use Canva API)
   - Generate a social media graphic from the blog title
   - Attach to the scheduled posts

6. **Update Notion** content calendar
   - Link social posts to the blog entry
   - Set Social Status: "Scheduled"
   - Add scheduled dates

**Configuration notes:**
- Review generated posts before they go live (add an approval step)
- Use Buffer or Hootsuite as the scheduling layer for optimal posting times
- Track engagement by creating a follow-up Zap that pulls social metrics back to Notion

---

## Recipe 10: Weekly Report --> Auto-Generated + Emailed

**Use case:** Every Friday, automatically compile a weekly report from all your data sources and email it to stakeholders.

**Trigger:** Schedule -- Every Friday at 4:00 PM

**Actions:**
1. **Query Notion** -- Tasks completed this week
   - Filter: Completed Date = This Week
   - Group by: Project

2. **Query Notion** -- Revenue this week
   - Filter: Payment Date = This Week
   - Sum: Total amount

3. **Query Notion** -- New leads this week
   - Filter: Created Date = This Week
   - Count: Total, by source

4. **Query Google Analytics** (if applicable)
   - Website visits this week
   - Top pages
   - Conversion rate

5. **Compile with ChatGPT**
   ```
   Create a professional weekly report from this data:

   Completed Tasks: {tasks}
   Revenue: {revenue}
   New Leads: {leads}
   Website Stats: {analytics}

   Format as:
   - Executive Summary (3 sentences)
   - Key Wins
   - Metrics Dashboard (use tables)
   - Next Week Priorities
   - Blockers/Risks
   ```

6. **Create Gamma presentation** (optional)
   - Send compiled report to Gamma API
   - Generate a 5-slide weekly summary deck

7. **Send Gmail** to stakeholders
   - Subject: "Weekly Report -- Week of {date}"
   - Body: {compiled_report}
   - Attachment: {gamma_deck} (if generated)

8. **Archive in Notion**
   - Create page in Reports database
   - Link all source data

**Configuration notes:**
- Customize the report sections based on your stakeholders' priorities
- Add YoY or MoM comparisons by querying historical data
- Set up a Monday version that focuses on the week ahead instead of the week behind

---

## Implementation Tips

1. **Start with Recipe 1 or 8** -- they have the highest immediate ROI
2. **Test with dummy data** before going live
3. **Add error handling** -- Zapier's built-in error notifications are sufficient to start
4. **Monitor for the first week** -- check that formatting and data mapping are correct
5. **Iterate** -- your first version won't be perfect, and that's fine
6. **Use Zapier Paths** for conditional logic (if X then do Y, else do Z)
7. **Use Zapier Sub-Zaps** to keep complex workflows modular and maintainable
