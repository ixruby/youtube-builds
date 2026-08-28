# GEO Competitive AI Visibility Analysis

> **Slash command:** `/geo-competitive <url> [competitor1] [competitor2] [competitor3]`
>
> **Purpose:** Compare a brand's AI visibility against competitors across the same set of queries to identify gaps and opportunities.

## Trigger

Activate when the user runs `/geo-competitive` followed by a website URL and competitor URLs, or when invoked by the master `/geo-audit` skill.

## Context

GEO is not just about absolute visibility -- it is about relative visibility. If your competitor is the one AI recommends and you are not, every AI-assisted decision goes to them. This skill runs a head-to-head comparison across multiple dimensions.

## Procedure

### Step 1: Identify All Brands

From the provided URLs:
1. Extract brand names from each domain
2. Use WebFetch on each homepage to understand their positioning
3. Confirm they are genuine competitors (same industry, overlapping audience)
4. If fewer than 3 competitors are provided, use WebSearch to identify additional competitors: `"[target brand]" alternatives OR competitors OR "vs"`

### Step 2: Define the Query Battleground

Create 10 queries that represent the competitive landscape:

**Category ownership queries (3):**
- "Best [category] tool"
- "Top [category] software [current year]"
- "[Category] for [primary use case]"

**Head-to-head queries (3):**
- "[Target] vs [Competitor 1]"
- "[Target] vs [Competitor 2]"
- "[Competitor 1] vs [Competitor 2]" (to see if target gets mentioned organically)

**Solution queries (2):**
- "How to [solve core problem]"
- "Best tool for [specific task]"

**Recommendation queries (2):**
- "What [category] should I use for [use case]?"
- "Recommend a [category] solution"

### Step 3: Run Comparative Search

For each of the 10 queries, use WebSearch and analyze results:

For every query, record which brands appear:

```
Query: "Best project management tool 2025"
  - Linear: Position 2, recommended in listicle
  - Asana: Position 1, featured snippet
  - Monday.com: Position 3, mentioned in comparison
  - Notion: Not found in top results
```

### Step 4: Build the Visibility Matrix

Create a comprehensive comparison matrix:

```
                    | Target | Comp 1 | Comp 2 | Comp 3 |
--------------------|--------|--------|--------|--------|
Query 1             |   Y/2  |  Y/1   |  Y/3   |   N    |
Query 2             |   N    |  Y/1   |   N    |  Y/2   |
Query 3             |  Y/1   |  Y/2   |  Y/3   |   N    |
...                 |  ...   |  ...   |  ...   |  ...   |
--------------------|--------|--------|--------|--------|
Total mentions      |  X/10  |  X/10  |  X/10  |  X/10  |
Avg position        |  X.X   |  X.X   |  X.X   |  X.X   |
#1 positions        |   X    |   X    |   X    |   X    |
```

Y = Yes (mentioned), N = No, number = position among competitors

### Step 5: Analyze Competitive Gaps

Identify three types of gaps:

**1. Visibility Gaps (brand is absent, competitors are present):**
- List every query where the target brand does NOT appear but at least one competitor DOES
- These are urgent opportunities -- the competitor is capturing AI mindshare

**2. Position Gaps (brand appears but below competitors):**
- List every query where the target appears but ranked below a competitor
- Analyze what the higher-ranked competitor's content does differently

**3. Uncontested Opportunities (no competitor has strong presence):**
- List any queries where ALL brands have weak or no presence
- These are blue-ocean opportunities for GEO first-mover advantage

### Step 6: Competitor Content Comparison

For each competitor that outperforms the target, briefly analyze why:

1. WebFetch their homepage and one key content page
2. Check for:
   - Better schema markup?
   - More FAQ content?
   - Stronger heading structure?
   - More quotable content patterns?
   - Better robots.txt policy (allowing AI crawlers)?
3. Identify 2-3 specific content strategies the competitor uses that the target does not

### Step 7: Score

Calculate the Competitive AI Visibility Score (0-100):

| Metric | Weight | Scoring |
|--------|--------|---------|
| Share of voice | 35% | (target mentions / total mentions across all brands) * 100 |
| Position ranking | 25% | Average position relative to competitors |
| Gap severity | 20% | Inverse of visibility gap count |
| Trend potential | 20% | Blue-ocean opportunities identified |

### Step 8: Generate Strategic Recommendations

**Quick wins (implement this week):**
- List 3 specific queries where the target is close to competitors and could overtake with minor content improvements
- Identify the exact content change needed for each

**Medium-term plays (implement this month):**
- Content strategies borrowed from higher-ranking competitors
- New content pieces to create for gap queries
- Schema and structure improvements based on competitor analysis

**Long-term strategy (implement this quarter):**
- Authority-building actions to shift overall competitive position
- Industry positioning moves (reports, tools, thought leadership)
- Defensive moves for queries where the target currently leads

## Output Format

```
## Competitive AI Visibility: [Target Brand]

### Score: XX/100
### Competitive Rank: #X of Y brands analyzed

### Summary
[2-3 sentence overview of competitive position]

### Visibility Matrix

| Query | [Target] | [Comp 1] | [Comp 2] | [Comp 3] |
|-------|----------|----------|----------|----------|
| ...   | ...      | ...      | ...      | ...      |

### Scoreboard

| Brand | Mentions | Avg Position | #1 Rankings | Overall |
|-------|----------|-------------|-------------|---------|
| ...   | X/10     | X.X         | X           | XX/100  |

### Visibility Gaps (Urgent)
1. Query: "[query]" -- [Competitor] appears, [Target] does not
   Action: [specific fix]
2. ...

### Position Gaps (Important)
1. Query: "[query]" -- [Target] at #X, [Competitor] at #1
   Why: [competitor advantage identified]
   Action: [specific fix]
2. ...

### Blue-Ocean Opportunities
1. Query: "[query]" -- No brand has strong presence
   Opportunity: [how to own this query]
2. ...

### Competitor Intelligence
#### [Competitor 1]
- Strengths: [what they do well for GEO]
- Weaknesses: [where they are vulnerable]
- Key content strategy: [what to learn from them]

#### [Competitor 2]
...

### Priority Recommendations
1. [HIGH] [specific action with expected impact]
2. [HIGH] [specific action]
3. [MED] [specific action]
4. [MED] [specific action]
5. [LOW] [specific action]
```

## Error Handling

- If competitor URLs are invalid or unreachable, note them as "Unable to analyze" and proceed with available competitors.
- If the competitive landscape is unclear (niche product, no obvious competitors), expand the search to adjacent categories and note the broader competitive frame.
- If the target brand dominates all queries, focus the analysis on *defensive* recommendations: how to maintain the lead and identify emerging threats.
- Minimum viable analysis requires the target brand and at least one competitor. If no competitors are available at all, switch to an absolute visibility analysis and recommend the user provide competitor URLs for a future re-run.
