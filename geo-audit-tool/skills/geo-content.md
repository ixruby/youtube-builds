# GEO Content Structure Audit

> **Slash command:** `/geo-content <url>`
>
> **Purpose:** Analyze a website's content structure for AI readability -- schema markup, FAQ blocks, structured data, heading hierarchy, and quotable content patterns.

## Trigger

Activate when the user runs `/geo-content` followed by a website URL, or when invoked by the master `/geo-audit` skill.

## Context

LLMs do not "browse" websites the way humans do. They consume structured, parseable content. A site that is beautiful to humans but unstructured to machines is invisible to AI search. This skill audits the structural elements that make content AI-readable and citable.

## Procedure

### Step 1: Identify Key Pages

From the provided URL, determine up to 5 high-priority pages to audit:

1. **Homepage** -- the primary URL
2. **About page** -- /about, /about-us, /company
3. **Product/Service page** -- the main offering page
4. **Pricing page** -- /pricing (if it exists)
5. **Blog/Resources** -- one representative blog post or resource page

Use WebFetch to retrieve the HTML of each page.

### Step 2: Schema Markup Analysis

For each page, check for structured data:

**JSON-LD (preferred by Google and most LLMs):**
- Look for `<script type="application/ld+json">` blocks
- Identify schema types: Organization, Product, FAQPage, Article, BreadcrumbList, LocalBusiness, Review, HowTo, etc.
- Validate the schema structure (are required fields present?)

**Microdata / RDFa:**
- Check for `itemscope`, `itemtype`, `itemprop` attributes
- Check for `vocab`, `typeof`, `property` attributes

**Record for each page:**
- Schema types found (or "none")
- Schema completeness (are all recommended fields populated?)
- Schema errors (malformed JSON-LD, missing required fields)

### Step 3: FAQ Content Analysis

FAQs are gold for AI citation. LLMs love question-answer pairs because they map directly to user queries.

For each page, check:
- **Dedicated FAQ section?** (look for FAQ headings, accordion elements, Q&A patterns)
- **FAQPage schema markup?** (JSON-LD with `@type: FAQPage`)
- **Question quality:** Are the questions phrased the way real users would ask them?
- **Answer quality:** Are answers concise, definitive, and quotable?
- **Question coverage:** Do the FAQs address the queries identified in the citability analysis?

### Step 4: Heading Hierarchy

LLMs use heading structure to understand content organization. Audit:

- **H1 usage:** Exactly one H1 per page? Is it descriptive?
- **H2-H6 hierarchy:** Logical nesting? No skipped levels?
- **Heading content:** Do headings contain keywords and convey meaning without reading body text?
- **Heading as questions:** Are any headings phrased as questions (strong GEO signal)?

### Step 5: Quotable Content Patterns

LLMs cite content that is easy to extract and attribute. Look for:

- **Definition patterns:** "X is..." or "X refers to..." statements
- **Statistic claims:** Concrete numbers, percentages, data points
- **Listicles and rankings:** Numbered lists, "top N" content
- **Comparison tables:** Feature comparison matrices
- **Expert quotes:** Attributed statements from named individuals
- **Bold/highlighted key points:** TL;DR sections, key takeaways

### Step 6: Content Freshness Signals

LLMs prefer current content. Check:

- **Last modified dates:** Are they recent? Are they visible?
- **Copyright year:** Is it current?
- **Content dates:** Blog posts, press releases -- when were they last published?
- **"Updated" signals:** "Last updated: [date]" markers

### Step 7: Technical AI Readability

Check elements that affect how AI crawlers process the site:

- **robots.txt:** Does it block AI crawlers? (GPTBot, Googlebot, PerplexityBot, ClaudeBot)
- **Meta robots:** noindex, nofollow tags?
- **Canonical URLs:** Properly set to avoid duplicate content confusion?
- **Page load / rendering:** Is content rendered server-side (readable) or client-side only (potentially invisible to crawlers)?
- **Content-to-code ratio:** Is there enough actual text content vs boilerplate HTML?

### Step 8: Score

Calculate the Content Structure Score (0-100):

| Metric | Weight | Scoring |
|--------|--------|---------|
| Schema markup | 25% | Types found, completeness, correctness |
| FAQ presence and quality | 25% | FAQ exists + schema + question quality |
| Heading hierarchy | 15% | Proper structure, keyword presence, question headings |
| Quotable content | 15% | Definitions, stats, lists, tables present |
| Content freshness | 10% | Recent updates, current dates |
| Technical readability | 10% | No AI blocks, SSR, clean markup |

### Step 9: Generate Recommendations

Prioritize by impact:

**HIGH impact (do these first):**
- Add FAQPage schema if missing
- Add Organization schema if missing
- Unblock AI crawlers in robots.txt
- Add JSON-LD structured data to key pages

**MEDIUM impact:**
- Restructure headings as questions where appropriate
- Add "last updated" dates to content
- Create definition-style opening paragraphs
- Add comparison tables and feature matrices

**LOW impact (nice to have):**
- Add BreadcrumbList schema
- Optimize heading hierarchy for perfect nesting
- Add Review schema for testimonials
- Create a dedicated FAQ page

## Output Format

```
## Content Structure Audit: [Brand Name]

### Score: XX/100

### Summary
[2-3 sentence overview]

### Schema Markup

| Page | Schema Types Found | Completeness | Issues |
|------|-------------------|--------------|--------|
| Homepage | Organization, WebSite | 80% | Missing logo field |
| ... | ... | ... | ... |

### FAQ Analysis
- FAQ sections found: X/5 pages
- FAQPage schema: [Present/Missing]
- Question quality: [Good/Needs work/Missing]

### Heading Structure
- Proper H1 usage: X/5 pages
- Clean hierarchy: X/5 pages
- Question headings: X found

### Quotable Content Score: XX/100
- Definitions: [count]
- Statistics: [count]
- Comparison tables: [count]
- Listicles: [count]

### Technical Readability
- AI crawlers blocked: [Yes/No]
- Server-side rendering: [Yes/No/Partial]
- Content freshness: [Current/Stale]

### Priority Recommendations
1. [HIGH] [specific action]
2. [HIGH] [specific action]
3. [MED] [specific action]
4. [MED] [specific action]
5. [LOW] [specific action]
```

## Error Handling

- If WebFetch cannot retrieve a page (403, timeout, etc.), note it as "Unable to analyze" and move to the next page.
- If the site is entirely JavaScript-rendered and WebFetch returns empty HTML, note this as a finding: "Site is client-rendered only, which limits AI crawler access."
- If no schema markup is found anywhere, this is itself a major finding -- the site has zero structured data for AI consumption.
