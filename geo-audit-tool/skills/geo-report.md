# GEO Report Generator

> **Slash command:** `/geo-report`
>
> **Purpose:** Generate a branded, professional HTML report from GEO audit results. Optionally convert to PDF.

## Trigger

Activate when the user runs `/geo-report`, or when invoked by the master `/geo-audit` skill after all sub-agents have completed.

## Context

The report is the deliverable. It is what the client sees, what justifies the fee, and what drives the upsell. It must be visually professional, data-rich, and actionable. The report should look like it came from a premium consulting firm, not a terminal output.

## Input

This skill expects audit results to be available from the preceding analysis. The results should contain scores and findings from each of the 5 audit dimensions:

1. AI Citability (from geo-citability)
2. Content Structure (from geo-content)
3. Authority Signals (from geo-authority)
4. AI Search Optimization (from master audit)
5. Competitive Visibility (from geo-competitive)

If any dimension is missing, the report should still generate with available data, marking missing sections as "Not analyzed."

## Report Structure

### Page 1: Cover

- Report title: "GEO Audit Report"
- Subtitle: "Generative Engine Optimization Analysis"
- Brand name and URL
- Date of audit
- Prepared by: [configurable -- defaults to "IX Ruby Agency"]

### Page 2: Executive Summary

- Overall GEO Score (large, prominent number out of 100)
- Score interpretation (Excellent 80+ / Good 60-79 / Needs Work 40-59 / Critical Below 40)
- 3-sentence summary of findings
- Top 3 priority actions
- Visual score breakdown (bar chart or gauge for each dimension)

### Page 3: AI Citability Analysis

- Citability score with visual gauge
- Query results table
- Key findings (bulleted)
- "What this means" explanation in plain language

### Page 4: Content Structure Audit

- Content structure score with visual gauge
- Schema markup findings table
- FAQ analysis summary
- Technical readability findings

### Page 5: Authority Signals

- Authority score with visual gauge
- Wikipedia presence status
- News coverage summary
- Industry recognition findings
- Citation pattern analysis

### Page 6: AI Search Visibility

- Visibility score with visual gauge
- Query-by-query results
- Visibility rate metrics
- Gap analysis

### Page 7: Competitive Analysis

- Competitive score with visual gauge
- Visibility matrix (full comparison table)
- Scoreboard ranking
- Gap identification
- Competitor intelligence summary

### Page 8: Recommendations

- Prioritized action list (HIGH / MEDIUM / LOW)
- Each recommendation includes:
  - What to do (specific action)
  - Why it matters (impact on AI visibility)
  - Estimated effort (hours/days)
  - Expected impact (score improvement estimate)
- Organized by timeline: This Week / This Month / This Quarter

### Page 9: Methodology

- Brief explanation of how the audit was conducted
- Tools and data sources used
- Limitations and caveats
- Recommendation for periodic re-audits

### Page 10: Next Steps / CTA

- "Want help implementing these recommendations?"
- Service tier overview (Audit / Strategy / Enterprise)
- Contact information
- Configurable CTA based on who is delivering the report

## HTML Template

Generate a single, self-contained HTML file with embedded CSS. No external dependencies.

### Design Requirements

- **Color scheme:** Dark navy (#1a1a2e) background for header/cover, white (#ffffff) content areas, accent color (#e94560) for scores and highlights, secondary accent (#0f3460) for section headers
- **Typography:** System font stack (Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif)
- **Layout:** Max-width 900px, centered, with generous whitespace
- **Score visuals:** Use CSS-only gauge/bar elements (colored progress bars with percentage labels)
- **Tables:** Clean, alternating row colors, responsive
- **Print-friendly:** Include `@media print` styles for clean PDF export (Ctrl+P or browser print)
- **Section breaks:** Each major section should start on a visual "new section" with a colored header bar

### Score Visualization

For each dimension score, render a visual bar:

```html
<div class="score-bar">
  <div class="score-label">AI Citability</div>
  <div class="score-track">
    <div class="score-fill" style="width: 72%"></div>
  </div>
  <div class="score-value">72/100</div>
</div>
```

Color the fill based on score:
- 80-100: Green (#27ae60)
- 60-79: Blue (#2980b9)
- 40-59: Orange (#f39c12)
- 0-39: Red (#e74c3c)

### Overall Score Display

Large, prominent circular or semi-circular gauge for the overall score on the executive summary page. Use CSS borders/gradients to create the visual -- no images or SVGs required.

## File Output

Save the report to:
```
./reports/geo-audit-[brand-slug]-[YYYY-MM-DD].html
```

Create the `reports/` directory if it does not exist.

After saving:
1. Print the file path to the terminal
2. Suggest the user open it in a browser: `start ./reports/geo-audit-[brand]-[date].html` (Windows) or `open` (macOS)
3. Mention that they can print to PDF from the browser (the print styles are included)

## Customization

The report should be easy to white-label. Key configurable elements:

- **Company name:** Defaults to "IX Ruby Agency" -- change in the cover page
- **Accent color:** Change the CSS variable `--accent` to match brand
- **Contact info:** Footer contact details
- **Logo:** Can be added as a base64-embedded image in the header

## Error Handling

- If audit data is incomplete, generate the report with available sections and clearly mark missing sections as "Analysis not available -- re-run the full audit to include this dimension."
- If the reports directory cannot be created, save to the current working directory instead.
- Always generate the HTML file, even if some data is estimated or placeholder. A partial report is better than no report.
