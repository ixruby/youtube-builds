# GEO Citability Analysis

> **Slash command:** `/geo-citability <url>`
>
> **Purpose:** Determine whether a brand is cited, mentioned, or recommended by major AI chatbots when users ask relevant questions.

## Trigger

Activate when the user runs `/geo-citability` followed by a website URL, or when invoked by the master `/geo-audit` skill.

## Context

AI citability is the single most important GEO metric. If ChatGPT, Gemini, and Perplexity do not mention your brand when users ask relevant questions, you are invisible to the fastest-growing search channel.

This skill tests real-world AI citability by formulating the queries a potential customer would ask, running them against AI search surfaces, and analyzing whether the target brand appears.

## Procedure

### Step 1: Identify the Brand and Industry

From the provided URL:
1. Extract the brand name from the domain
2. Visit the homepage using WebFetch to understand what the company does
3. Identify the industry, category, and primary value proposition
4. Note the target audience (B2B, B2C, enterprise, SMB, etc.)

### Step 2: Generate Test Queries

Create 10 queries that a potential customer would realistically ask an AI chatbot. These should span:

**Category queries (3):**
- "What is the best [category] tool?"
- "Top [category] software in 2025"
- "Best [category] for [target audience]"

**Comparison queries (3):**
- "[Brand] vs [known competitor]"
- "Alternatives to [known competitor]"
- "[Category] comparison"

**Problem queries (2):**
- "How to [solve problem the brand solves]"
- "Best way to [task the brand helps with]"

**Recommendation queries (2):**
- "What [category] tool should I use?"
- "Recommend a [category] solution for [use case]"

### Step 3: Test AI Citability

For each query, use WebSearch to simulate what AI search surfaces would return:

1. Run the query through web search
2. Analyze the top results for brand mentions
3. Check if the brand appears in featured snippets, knowledge panels, or "People Also Ask" boxes
4. Note the position and context of any mention

For each query, record:
- **Query text**
- **Brand mentioned?** (yes/no)
- **Position** (1st mention, 2nd, 3rd, or not present)
- **Context** (recommended, listed, compared, or just mentioned)
- **Sentiment** (positive, neutral, negative)
- **Competitors mentioned instead** (if brand is absent)

### Step 4: Analyze Citation Patterns

Look for patterns across all 10 queries:

- **Citation rate:** What percentage of queries mention the brand?
- **Citation quality:** Is the brand recommended or just listed?
- **Citation consistency:** Is it mentioned across different query types?
- **Competitor dominance:** Which competitors appear more often?
- **Gap queries:** Which queries SHOULD mention the brand but do NOT?

### Step 5: Score

Calculate the AI Citability Score (0-100):

| Metric | Weight | Scoring |
|--------|--------|---------|
| Citation rate | 40% | (queries with mention / total queries) * 100 |
| Citation quality | 25% | Average quality across mentions (recommended=100, compared=75, listed=50, mentioned=25) |
| Citation consistency | 20% | Presence across all query types (category + comparison + problem + recommendation) |
| Competitive position | 15% | Relative ranking vs competitors in mentions |

### Step 6: Generate Recommendations

Based on the findings, produce specific, actionable recommendations:

**If citation rate is low (< 30%):**
- The brand has a fundamental visibility problem
- Recommend: Create authoritative, quotable content that directly answers common queries
- Recommend: Build presence on platforms LLMs heavily reference (Wikipedia, Reddit, major review sites)
- Recommend: Ensure the brand name is consistently used across all web properties

**If citation quality is low (listed but not recommended):**
- The brand is known but not trusted
- Recommend: Build case studies, testimonials, and third-party validation
- Recommend: Create comparison content that positions the brand favorably
- Recommend: Get featured in industry roundups and "best of" lists

**If competitors dominate:**
- Identify what competitors are doing that the brand is not
- Recommend: Match competitor content strategies, then differentiate
- Recommend: Target long-tail queries where competition is lower

## Output Format

Return a structured analysis:

```
## AI Citability Analysis: [Brand Name]

### Score: XX/100

### Summary
[2-3 sentence overview of findings]

### Query Results

| # | Query | Mentioned? | Position | Context | Competitors Found |
|---|-------|-----------|----------|---------|-------------------|
| 1 | ...   | Yes/No    | ...      | ...     | ...               |
...

### Citation Metrics
- Citation Rate: XX% (X/10 queries)
- Average Citation Quality: XX/100
- Citation Consistency: XX/100
- Competitive Position: #X of Y brands tested

### Key Findings
1. [finding]
2. [finding]
3. [finding]

### Priority Recommendations
1. [HIGH] [recommendation with specific action]
2. [HIGH] [recommendation]
3. [MED] [recommendation]
4. [MED] [recommendation]
5. [LOW] [recommendation]
```

## Error Handling

- If WebSearch is unavailable, clearly state that live AI citability testing could not be performed and provide methodology guidance for manual testing instead.
- If the brand is extremely niche, adjust expectations -- not every brand will be cited for broad category queries. Focus on long-tail queries specific to their niche.
- Always provide actionable recommendations regardless of the score.
