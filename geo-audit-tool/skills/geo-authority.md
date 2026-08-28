# GEO Authority Signals Check

> **Slash command:** `/geo-authority <url>`
>
> **Purpose:** Assess a brand's authority signals that LLMs use to determine trustworthiness and citation worthiness.

## Trigger

Activate when the user runs `/geo-authority` followed by a website URL, or when invoked by the master `/geo-audit` skill.

## Context

LLMs do not rank pages by backlinks the way Google does. Instead, they assess authority through a different set of signals: Is this brand mentioned on Wikipedia? Is it cited in academic or industry publications? Does it appear in trusted news sources? Is it referenced by other authoritative entities?

Authority signals are the trust layer of GEO. A brand can have perfect content structure and still be invisible if LLMs do not consider it authoritative enough to cite.

## Procedure

### Step 1: Wikipedia Presence

Wikipedia is one of the highest-authority sources in LLM training data. Check:

1. **Search for a Wikipedia article** about the brand using WebSearch: `site:wikipedia.org "[brand name]"`
2. **Dedicated article?** Does the brand have its own Wikipedia page?
3. **Mentioned in other articles?** Is the brand referenced in industry, category, or competitor Wikipedia pages?
4. **Article quality** (if it exists): Stub? Start? C-class? Is it well-sourced?
5. **Notable absence?** Is the brand large enough that it SHOULD have a Wikipedia page but does not?

**Scoring:**
- Dedicated, well-maintained Wikipedia article: 100
- Dedicated stub article: 70
- Mentioned in other Wikipedia articles: 50
- No Wikipedia presence at all: 0

### Step 2: News and Press Coverage

LLMs are trained on news corpora. Consistent press coverage builds authority.

1. Search for recent news mentions: `"[brand name]" news` via WebSearch
2. Count mentions in the past 12 months
3. Identify the tier of publications:
   - **Tier 1:** TechCrunch, Forbes, NYT, WSJ, Bloomberg, Reuters, BBC
   - **Tier 2:** Industry-specific publications, VentureBeat, The Verge, Wired
   - **Tier 3:** Local news, niche blogs, press release syndication
4. Note the context: Is the brand the subject of articles, or just mentioned in passing?

**Scoring:**
- 5+ Tier 1 mentions in past year: 100
- Tier 1 + Tier 2 mix: 75
- Tier 2 only: 50
- Tier 3 only or press releases: 25
- No meaningful press coverage: 0

### Step 3: Industry Recognition

LLMs learn from industry reports, awards, and recognitions.

1. Search for: `"[brand name]" award OR recognition OR "best" OR "top" OR "leader"`
2. Check for presence in:
   - **Analyst reports:** Gartner Magic Quadrant, Forrester Wave, G2 Grid
   - **Award lists:** Industry awards, "Best of" compilations
   - **Review platforms:** G2, Capterra, Trustpilot, Product Hunt (with high ratings)
   - **Conference mentions:** Speaking engagements, sponsorships at major events
3. Note recency -- recognition from 5 years ago carries less weight than recent

**Scoring:**
- Major analyst report inclusion: 100
- Industry awards + strong review presence: 75
- Review platform presence with good ratings: 50
- Minimal recognition: 25
- No discernible industry recognition: 0

### Step 4: Citation and Reference Patterns

Beyond news and Wikipedia, check how the brand is referenced across the web.

1. Search: `"[brand name]" -site:[brand domain]` to find external mentions
2. Look for:
   - **Comparison articles:** "X vs Y" posts on third-party sites
   - **Listicle inclusions:** "Top 10 [category] tools" lists
   - **Tutorial references:** "How to do X with [brand]" guides on other sites
   - **Reddit/forum mentions:** Organic discussions recommending the brand
   - **Academic citations:** Papers or studies referencing the brand (rare but powerful)

3. Assess the diversity of sources -- mentions from many different domains signal broader authority than mentions from a few

**Scoring:**
- Diverse, organic mentions across many source types: 100
- Moderate presence in comparisons and listicles: 70
- Some mentions but concentrated in few sources: 40
- Minimal external references: 15
- No meaningful external citations: 0

### Step 5: Founder/Leadership Authority

LLMs sometimes associate brand authority with the authority of key individuals.

1. Search for the CEO/founder name
2. Check for:
   - Personal Wikipedia page
   - Verified social media with substantial following
   - Published books or articles
   - Conference keynotes or podcast appearances
   - Quoted as expert in news articles

**Scoring:**
- Founder has strong personal brand and Wikipedia presence: 100
- Founder is known in industry but no Wikipedia: 60
- Founder has minimal public presence: 20

### Step 6: Overall Authority Score

Calculate the weighted Authority Score (0-100):

| Signal | Weight | Score |
|--------|--------|-------|
| Wikipedia presence | 30% | 0-100 |
| News coverage | 25% | 0-100 |
| Industry recognition | 20% | 0-100 |
| Citation patterns | 15% | 0-100 |
| Leadership authority | 10% | 0-100 |

### Step 7: Generate Recommendations

**If Wikipedia is missing (and brand qualifies):**
- Research notability criteria for the relevant category
- Recommend gathering reliable secondary sources needed for a Wikipedia article
- Note: Do NOT recommend creating the article yourself (conflict of interest) -- recommend engaging a Wikipedia consultant

**If news coverage is low:**
- Recommend a PR strategy targeting Tier 2 publications as stepping stones
- Suggest contributing bylined articles to industry publications
- Recommend newsjacking: commenting on industry trends with data-backed insights

**If industry recognition is lacking:**
- Recommend submitting for industry awards
- Encourage collecting and publishing case studies
- Suggest applying for analyst report inclusion (G2, Capterra at minimum)

**If citations are sparse:**
- Create link-worthy content: original research, industry reports, free tools
- Engage in community discussions (Reddit, HackerNews, industry forums)
- Guest post on relevant blogs with genuine value

## Output Format

```
## Authority Signals Analysis: [Brand Name]

### Score: XX/100

### Summary
[2-3 sentence overview]

### Wikipedia Presence
- Status: [Dedicated article / Mentioned in other articles / Not present]
- Details: [specifics]
- Recommendation: [action if needed]

### News Coverage (Past 12 Months)
- Tier 1 mentions: X
- Tier 2 mentions: X
- Tier 3 mentions: X
- Notable articles: [list top 3-5]
- Coverage trend: [Increasing / Stable / Declining / None]

### Industry Recognition
- Analyst reports: [list]
- Awards: [list]
- Review platforms: [platform: rating]
- Overall recognition level: [Strong / Moderate / Weak / None]

### External Citations
- Comparison articles: X found
- Listicle inclusions: X found
- Community mentions: [Active / Some / None]
- Citation diversity: [High / Medium / Low]

### Leadership Authority
- Key person: [Name, Title]
- Public profile strength: [Strong / Moderate / Weak]

### Priority Recommendations
1. [HIGH] [specific action]
2. [HIGH] [specific action]
3. [MED] [specific action]
4. [MED] [specific action]
5. [LOW] [specific action]
```

## Error Handling

- If the brand is very new (< 1 year), set appropriate expectations. New brands will naturally have lower authority scores. Focus recommendations on building foundation signals.
- If the brand operates in a niche where Wikipedia notability is unlikely, deprioritize that signal and redistribute weight to news coverage and citations.
- Always frame findings constructively. Low authority is an opportunity, not a failure.
