# Analytics Dashboard Builder Command

Paste this into Claude Code to build an interactive HTML dashboard from your connected data sources.

---

## Command

```
Build me an analytics dashboard. Follow these steps exactly:

STEP 1 -- GATHER DATA
Pull data from these sources using MCPs:

Stripe (if connected):
- Monthly recurring revenue (MRR) for the last 6 months
- Total revenue this month vs last month
- Number of active subscriptions
- Recent transactions (last 10)
- Churn rate (cancellations / total subscribers)

Supabase (if connected):
- Total users and new users this week
- Daily active users for the last 30 days
- Top 5 most-used features (if tracked)

Google Sheets (if connected, via Playwright as fallback):
- Any metrics spreadsheet I specify

If a data source is not connected, skip it and note it in the dashboard as "Not connected."

STEP 2 -- DESIGN THE DASHBOARD
Build a single self-contained HTML file with:

Layout:
- Top bar: Dashboard title, last-updated timestamp, refresh instructions
- KPI cards row: 4-6 large metric cards (value + label + trend arrow)
- Charts section: 2-3 charts using Chart.js (loaded from CDN)
- Data table: Recent transactions or activity log
- Footer: Data source status (connected / not connected for each)

Style:
- Dark theme: background #0F172A, cards #1E293B, text #F8FAFC
- Accent color: #3B82F6 (blue) for positive metrics
- Warning color: #EF4444 (red) for negative trends
- Font: Inter from Google Fonts
- Fully responsive (works on desktop and mobile)
- No external dependencies except Chart.js CDN and Google Fonts

Charts (using Chart.js):
- Line chart: Revenue trend (last 6 months)
- Bar chart: New users per week (last 8 weeks)
- Doughnut chart: Revenue by plan/tier (if available)

STEP 3 -- ADD INTERACTIVITY
- Hover tooltips on all charts showing exact values
- Click on a KPI card to highlight its related chart
- Date range text in the header
- Sortable data table (click column headers)

STEP 4 -- OUTPUT
Save to: ./dashboards/dashboard-YYYY-MM-DD.html

Then open it in the browser using Playwright MCP for a preview screenshot.
Also save a summary to: ./dashboards/dashboard-YYYY-MM-DD-summary.md with just the KPI numbers.
```

---

## Data Source Configuration

The dashboard auto-detects which MCPs are connected. Configure your sources:

| Source | MCP Required | What It Provides |
|--------|-------------|-----------------|
| Stripe | `claude.ai/Stripe` | Revenue, subscriptions, transactions, churn |
| Supabase | `claude.ai/Supabase` | Users, signups, feature usage, database queries |
| Google Sheets | Playwright fallback | Any custom metrics you track in spreadsheets |
| Google Analytics | Playwright fallback | Traffic, sessions, page views, bounce rate |
| GitHub | `gh` CLI | Commits, PRs, issues, deployment frequency |

## Customization

**Change the theme to light mode:**
```
Use a light theme instead: background #FFFFFF, cards #F8FAFC, text #1A1A1A.
```

**Add specific metrics:**
```
Also include these custom KPIs:
- Customer acquisition cost (CAC): $[X] (I'll provide this)
- Lifetime value (LTV): $[X] (I'll provide this)
- LTV/CAC ratio: calculate from above
```

**Weekly email report:**
```
After building the dashboard, also create a plain-text summary suitable for a weekly email. Include all KPIs with week-over-week changes. Save to ./dashboards/weekly-report-YYYY-MM-DD.md
```

**Compare periods:**
```
Add a comparison section: this month vs last month for all metrics. Show percentage change with green (up) or red (down) arrows.
```

## Scheduling

Generate a fresh dashboard weekly:

```
/schedule "Weekly Dashboard" --cron "0 9 * * 1" --prompt "Build me an analytics dashboard..."
```

This runs every Monday at 9:00 AM.

## Versioning Strategy

Every dashboard is saved with a date suffix. This gives you automatic versioning:

```
dashboards/
  dashboard-2026-04-01.html
  dashboard-2026-04-01-summary.md
  dashboard-2026-04-07.html
  dashboard-2026-04-07-summary.md
  dashboard-2026-04-14.html
  dashboard-2026-04-14-summary.md
```

Compare any two by opening them side by side in your browser.

## Token Usage

- Stripe + Supabase: approximately 5,000-8,000 tokens
- Adding Google Sheets: +2,000 tokens
- Adding GitHub: +1,500 tokens
- Keep it under 10,000 tokens per run by limiting date ranges and row counts
