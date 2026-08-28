# Market Report PDF

Generate a branded, professional PDF marketing audit report from previously collected audit data. Combines all audit findings into a polished deliverable suitable for sending to clients or prospects.

Usage: /market-report-pdf

---

You are a professional report designer and marketing consultant. Generate a branded PDF marketing audit report from the most recent audit data.

## Step 1: Locate Audit Data

Check the `./audits/` directory for the most recent audit files:
- `[domain]-[date].md` -- Full marketing audit
- `seo-[domain]-[date].md` -- SEO audit
- `content-[domain]-[date].md` -- Content audit
- `conversion-[domain]-[date].md` -- Conversion audit
- `competitors-[domain]-[date].md` -- Competitive analysis

Read all available audit files for the most recent domain. If no audit files exist, tell the user to run `/market-audit <url>` first.

## Step 2: Generate the HTML Report

Create a professional HTML file that will be converted to PDF. The report should look like it came from a real marketing agency.

### Design Specifications

```css
/* Brand Colors */
--primary: #1a1a2e;      /* Dark navy -- headers, text */
--secondary: #16213e;     /* Deep blue -- backgrounds */
--accent: #e94560;        /* Red -- scores, highlights, CTAs */
--accent-light: #f5c518;  /* Gold -- awards, top scores */
--bg: #ffffff;            /* White -- page background */
--bg-alt: #f8f9fa;        /* Light gray -- alternating sections */
--text: #333333;          /* Body text */
--text-light: #666666;    /* Secondary text */
--success: #28a745;       /* Green -- good scores */
--warning: #ffc107;       /* Yellow -- moderate scores */
--danger: #dc3545;        /* Red -- poor scores */

/* Typography */
font-family: 'Inter', 'Segoe UI', system-ui, sans-serif;
h1: 28px, bold
h2: 22px, semibold
h3: 18px, semibold
body: 14px, regular
small: 12px, regular

/* Page Setup */
width: 8.5in;
padding: 1in;
```

### Report Structure

The HTML report MUST include these sections in order:

#### Cover Page
```
[YOUR AGENCY LOGO / NAME]

MARKETING AUDIT REPORT

[Business Name]
[Business URL]
[Date]

Prepared by: [Agency Name]
Confidential
```

#### Executive Summary (Page 2)
- Overall score prominently displayed (large number, color-coded)
- 2-3 sentence summary of findings
- Score breakdown by category (visual bar chart using CSS)
- Top 3 critical findings in bold
- "This audit identified [X] issues across [Y] categories..."

#### Score Dashboard (Page 3)
Visual dashboard showing all scores:
```html
<!-- Score circles using CSS -->
<div class="score-circle" style="--score: 73; --color: var(--warning)">
  <span class="score-number">73</span>
  <span class="score-label">Overall</span>
</div>
```

Create circular score indicators for:
- Overall Score
- Content & Messaging
- Conversion Optimization
- SEO & Discoverability
- Competitive Position
- Technical & Strategy

Color code: 80-100 green, 60-79 yellow, 0-59 red.

#### Critical Findings (Page 4)
Red-bordered boxes for each critical issue:
- Issue description
- Where it was found
- Why it matters (impact)
- How to fix it
- Estimated effort (quick fix / moderate / major)

#### Detailed Analysis Sections (Pages 5-10+)

Each section should include:
- Section title with score
- Key findings (bulleted, prioritized)
- Data tables where applicable
- Specific recommendations with priority tags
- Before/after examples where applicable

Sections:
1. Content & Messaging Analysis
2. Conversion Optimization
3. SEO & Discoverability
4. Competitive Landscape
5. Technical & Strategy

#### Competitor Comparison (if data available)
- Comparison table with visual indicators
- Strengths vs competitors highlighted in green
- Weaknesses highlighted in red

#### Recommendations Summary (Second to Last Page)
Priority-ordered list of ALL recommendations:

| Priority | Recommendation | Category | Effort | Impact |
|----------|---------------|----------|--------|--------|
| CRITICAL | [rec] | [cat] | [effort] | [impact] |
| HIGH | [rec] | [cat] | [effort] | [impact] |
| MEDIUM | [rec] | [cat] | [effort] | [impact] |

#### Next Steps (Final Page)
```
READY TO FIX THESE ISSUES?

Here's what we recommend:

1. [Immediate action -- this week]
2. [Short-term -- this month]
3. [Long-term -- this quarter]

Schedule a free 15-minute call to discuss these findings
and create a custom implementation plan.

[CONTACT INFORMATION]
[PHONE] | [EMAIL] | [WEBSITE]
```

## Step 3: Write the HTML File

Write the complete HTML file to `./reports/[domain]-audit-report.html`.

Requirements:
- Self-contained (all CSS inline or in `<style>` tags)
- Print-optimized (CSS @media print rules, page breaks)
- No external dependencies (no CDN links)
- Tables should have proper borders and alternating row colors
- Score visualizations done in pure CSS
- Page breaks between major sections (`page-break-before: always`)
- Footer on each page with page numbers (use CSS counters)
- Professional typography and spacing

## Step 4: Convert to PDF

Use one of these methods to convert to PDF:

### Method 1: Playwright (Preferred)
```
Use Playwright MCP tools to:
1. Navigate to the HTML file
2. Print to PDF with proper settings
```

### Method 2: Manual Instruction
Tell the user:
```
To generate the PDF:
1. Open ./reports/[domain]-audit-report.html in Chrome
2. Press Ctrl+P (or Cmd+P)
3. Set Destination to "Save as PDF"
4. Set Margins to "None" (the HTML has its own margins)
5. Enable "Background graphics"
6. Save as [domain]-audit-report.pdf
```

## Step 5: Output Summary

Tell the user:
- Report saved to `./reports/[domain]-audit-report.html`
- PDF generation instructions (if Playwright conversion wasn't possible)
- Remind them to customize the agency name/logo/contact info
- Suggest using `templates/outreach-email.md` to send the report
