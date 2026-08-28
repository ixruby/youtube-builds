# GEO Audit -- Master Orchestrator

> **Slash command:** `/geo-audit <url> [competitor1] [competitor2] [competitor3]`
>
> **Purpose:** Run a comprehensive Generative Engine Optimization audit across 5 parallel dimensions and produce a unified report.

## Trigger

Activate when the user runs `/geo-audit` followed by a website URL and optional competitor URLs.

## Input Parsing

Extract from the user's command:
- `TARGET_URL` -- the primary website to audit (required)
- `TARGET_BRAND` -- infer the brand name from the domain (e.g., `linear.app` -> `Linear`)
- `COMPETITORS` -- up to 3 competitor URLs (optional, but recommended)
- If no competitors are provided, attempt to identify 3 likely competitors based on the target's industry

## Execution Plan

Run all 5 sub-agents in parallel using the Task tool (or sequentially if Task is unavailable). Each sub-agent loads its own skill file and works independently.

### Sub-Agent 1: AI Citability Analysis

**Skill:** `geo-citability.md`

**Task:** Determine whether the target brand is cited, mentioned, or recommended by major AI chatbots (ChatGPT, Gemini, Perplexity) when users ask relevant questions.

**Pass to sub-agent:**
- TARGET_URL
- TARGET_BRAND
- Industry/category (inferred from the site)
- 5-10 relevant queries a potential customer would ask an AI chatbot

### Sub-Agent 2: Content Structure Audit

**Skill:** `geo-content.md`

**Task:** Analyze the target website's content structure for AI readability -- schema markup, FAQ sections, structured data, heading hierarchy, quotable statements.

**Pass to sub-agent:**
- TARGET_URL
- Up to 5 key pages to analyze (homepage, about, pricing, product, blog)

### Sub-Agent 3: Authority Signals Check

**Skill:** `geo-authority.md`

**Task:** Assess the brand's authority signals that LLMs use to determine trustworthiness -- Wikipedia presence, academic citations, news mentions, industry recognition.

**Pass to sub-agent:**
- TARGET_URL
- TARGET_BRAND
- Industry context

### Sub-Agent 4: AI Search Optimization

**Skill:** Handled within this master audit.

**Task:** Test how the site currently appears in AI-generated search results. This is done by running actual queries against AI search tools and analyzing the responses.

**Method:**
1. Use WebSearch to run 10 industry-relevant queries
2. For each query, check if the target brand appears in the results
3. Note the position, context, and framing of any mentions
4. Identify queries where the brand SHOULD appear but does NOT

### Sub-Agent 5: Competitive AI Visibility

**Skill:** `geo-competitive.md`

**Task:** Compare the target brand's AI visibility against competitors across the same set of queries.

**Pass to sub-agent:**
- TARGET_URL and TARGET_BRAND
- COMPETITOR_URLS and COMPETITOR_BRANDS
- The same 10 queries used in Sub-Agent 4

## Collecting Results

After all sub-agents complete, collect their outputs into a unified data structure:

```
audit_results = {
  target: {
    url: TARGET_URL,
    brand: TARGET_BRAND,
    industry: <inferred>
  },
  citability: {
    score: <0-100>,
    mentions_found: <count>,
    platforms_tested: ["ChatGPT", "Gemini", "Perplexity"],
    details: [...]
  },
  content_structure: {
    score: <0-100>,
    schema_types_found: [...],
    faq_present: <bool>,
    structured_data_score: <0-100>,
    recommendations: [...]
  },
  authority: {
    score: <0-100>,
    wikipedia_present: <bool>,
    news_mentions: <count>,
    citation_quality: <rating>,
    details: [...]
  },
  ai_search: {
    score: <0-100>,
    queries_tested: <count>,
    queries_mentioned: <count>,
    visibility_rate: <percentage>,
    details: [...]
  },
  competitive: {
    score: <0-100>,
    ranking_vs_competitors: <position>,
    competitor_scores: {...},
    gaps: [...]
  },
  overall_score: <0-100>,
  priority_recommendations: [top 10 actions ranked by impact]
}
```

## Overall Score Calculation

Weighted average of the 5 dimension scores:

- AI Citability: 30% (most important -- are you actually being cited?)
- Content Structure: 20% (foundation for citability)
- Authority Signals: 20% (trust signals LLMs rely on)
- AI Search Optimization: 15% (current visibility)
- Competitive Position: 15% (relative standing)

## Report Generation

After collecting all results, invoke the `/geo-report` skill to generate the final deliverable.

Pass the complete `audit_results` object to the report generator.

## Output to User

1. Print a summary table in the terminal:

```
=== GEO AUDIT RESULTS: [Brand Name] ===

Overall GEO Score: XX/100

  AI Citability:      XX/100  [bar visualization]
  Content Structure:  XX/100  [bar visualization]
  Authority Signals:  XX/100  [bar visualization]
  AI Search Visibility: XX/100  [bar visualization]
  Competitive Position: XX/100  [bar visualization]

Top 3 Priority Actions:
  1. [action]
  2. [action]
  3. [action]

Full report saved to: ./reports/geo-audit-[brand]-[date].html
```

2. Save the full HTML report to the project directory.

## Error Handling

- If WebSearch/WebFetch tools are unavailable, fall back to analyzing publicly available information and clearly note the limitation in the report.
- If a sub-agent fails, complete the audit with the remaining dimensions and mark the failed dimension as "Unable to assess" with an explanation.
- If no competitors are provided and none can be inferred, skip the competitive analysis and adjust score weights accordingly.
- Always produce a report, even if partial. A partial audit with clear caveats is more valuable than no audit.
