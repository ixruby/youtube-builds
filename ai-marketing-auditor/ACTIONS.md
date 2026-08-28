# Actions: Start an AI Marketing Agency With This Tool

Step-by-step playbook to go from zero to revenue using the AI Marketing Auditor.

## Week 1: Setup and First Audits

### Day 1-2: Environment Setup
1. Install Claude Code if not already installed
2. Copy the skills to your Claude Code commands directory:
   ```bash
   cp -r skills/ ~/.claude/commands/
   ```
3. Test the master audit skill on your own website or a test site:
   ```
   /market-audit https://your-site.com
   ```
4. Review the output -- make sure all 5 agents produce results
5. Test PDF report generation:
   ```
   /market-report-pdf
   ```

### Day 3-4: Pick Your Niche
1. Choose ONE industry to start (recommended: med spas or dental practices)
2. Search Google Maps for businesses in your city in that niche
3. Make a list of 20-30 businesses with websites
4. Prioritize businesses with:
   - Websites that look outdated (visual inspection)
   - No SSL certificate (http:// instead of https://)
   - Few Google reviews
   - No blog or content marketing
   - Slow loading pages

### Day 5-7: Run Your First Batch of Audits
1. Run `/market-audit` on your top 10 prospects
2. Generate PDF reports for each one
3. Note the most critical findings for each business
4. Customize the outreach email template for each prospect
5. Send the first batch of outreach emails with PDF reports attached

## Week 2: Outreach and Follow-Up

### Day 8-10: Send Outreach
1. Send 5 personalized audit emails per day using `templates/outreach-email.md`
2. For each email:
   - Lead with their biggest critical finding
   - Attach the full PDF report
   - Include a specific, actionable recommendation
   - End with a soft CTA (free 15-min call, not a hard sell)
3. Track opens and replies (use a tool like Mailtrack or HubSpot free)

### Day 11-12: Follow Up on Non-Responses
1. Send a follow-up 3 days after the initial email
2. Lead with a different finding from the audit
3. Keep it short -- 3 sentences max
4. Example: "Quick follow-up -- I also noticed your Google Business listing is missing service hours, which is costing you local search visibility. Happy to show you the quick fix."

### Day 13-14: Take Calls
1. For anyone who responds, schedule a 15-minute screen share
2. On the call:
   - Walk through the audit report live
   - Show them their site vs a competitor's site
   - Ask about their current marketing spend
   - Propose a 3-month engagement to fix the critical issues
3. Follow up with a proposal within 24 hours

## Week 3-4: Close and Deliver

### Closing the Deal
1. Send a simple proposal (not 20 pages -- 1 page):
   - What you'll fix (top 5 critical issues from the audit)
   - Timeline (first fixes within 1 week)
   - Price ($2,000-3,000/month to start)
   - What they get each month (audit report + fixes + optimization)
2. Offer a "quick win" -- fix one critical issue for free before they sign
3. Use monthly retainer billing (Stripe, PayPal, or invoice)

### Delivering Results
1. Start with the highest-impact fixes from the audit
2. Run a fresh audit after implementing fixes to show improvement
3. Send a monthly report showing:
   - Before/after scores
   - What was fixed
   - What's next
   - Traffic/lead changes if you have access to their analytics

## Ongoing: Scale

### Month 2: Systematize
- Create email templates for each follow-up stage
- Build a CRM spreadsheet to track prospects and clients
- Run audits on a new batch of 20 businesses per week
- Aim for 3-5 retainer clients at $2-3K each

### Month 3: Expand
- Add a second niche (e.g., dental if you started with med spas)
- Hire a virtual assistant to handle scheduling and follow-ups
- Create a simple landing page for your agency
- Start asking happy clients for referrals and testimonials

### Month 4+: Agency Mode
- Systematize delivery (checklists for each audit finding fix)
- Consider subcontractors for implementation work
- Raise prices as you get more testimonials
- Expand to new cities or go nationwide for your niche
- Target revenue: $10-20K/month with 5-8 retainer clients

## Quick Reference: Daily Routine

| Time | Activity |
|------|----------|
| 9:00 AM | Run 3-5 new audits on prospect websites |
| 10:00 AM | Generate PDF reports, personalize outreach emails |
| 11:00 AM | Send outreach emails + follow up on previous sends |
| 12:00 PM | Client calls (if any scheduled) |
| 1:00 PM | Implement fixes for existing retainer clients |
| 3:00 PM | Run fresh audits on client sites to measure progress |
| 4:00 PM | Update CRM, plan next day's prospects |

## Pricing Objection Handlers

**"That's too expensive"**
> "The audit found that your broken contact form alone is likely costing you 5-10 leads per month. At your average ticket of $X, that's $Y,000/month in lost revenue. My fee pays for itself in the first week."

**"I already have a marketing person"**
> "Great -- this audit can help them prioritize. Most marketing teams are focused on campaigns and content, not technical SEO and conversion optimization. I handle the infrastructure they're not looking at."

**"I need to think about it"**
> "Totally understand. While you're thinking, I'll go ahead and fix that broken meta description on your homepage -- it takes 2 minutes and will help your Google listing immediately. No charge."

**"Can you do it cheaper?"**
> "I can do a smaller scope -- just the SEO fixes for $1,200/month. But the audit showed your conversion issues are actually the bigger revenue leak. Up to you where we start."

## Metrics to Hit

| Metric | Month 1 | Month 3 | Month 6 |
|--------|---------|---------|---------|
| Audits run | 40 | 80 | 100+ |
| Outreach emails sent | 30 | 60 | 80+ |
| Calls booked | 5-8 | 10-15 | 15-20 |
| Clients closed | 1-2 | 3-5 | 5-8 |
| Monthly revenue | $2-4K | $8-15K | $15-25K |
