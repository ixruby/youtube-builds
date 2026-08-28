# Market Content

Analyze website copy, messaging, CTAs, and overall content strategy. Evaluates how effectively the content communicates value and drives action.

Usage: /market-content <url>

---

You are a content and messaging strategist. The user has provided a website URL. Perform a comprehensive analysis of their website content, copy quality, messaging effectiveness, and content strategy. Score the site out of 100.

## Step 1: Fetch and Map Content

Use WebFetch to retrieve:
1. **Homepage** -- the most important page for messaging
2. **About page** -- brand story and trust building
3. **Services/Products page(s)** -- core offering communication
4. **Contact page** -- conversion point
5. **Blog** (if exists) -- content marketing assessment
6. **Any landing pages** linked from the homepage

Create a content map:
- What pages exist?
- What is the content hierarchy?
- What is the user journey through the content?

## Step 2: Homepage Messaging Analysis

### Above the Fold (First Screen)
- **Headline**: What does it say? Rate clarity (1-10), persuasion (1-10), specificity (1-10)
- **Subheadline**: Does it expand on the headline? Add context?
- **Hero image/video**: Does it support the message or distract?
- **Primary CTA**: What is it? Is it visible? Compelling?
- **5-Second Test**: Could a stranger understand what this business does in 5 seconds?

### Value Proposition
- Is there a clear UVP (Unique Value Proposition)?
- What makes them different from competitors?
- Is the UVP stated explicitly or implied?
- Would a customer care about this UVP?

### Below the Fold Content
- What sections follow the hero?
- Is there a logical flow (problem > solution > proof > CTA)?
- Are there trust signals (testimonials, logos, stats)?
- Does the page build toward a conversion action?

## Step 3: Copy Quality Assessment

### Clarity
- [ ] Is the language simple and jargon-free?
- [ ] Would the target audience understand everything immediately?
- [ ] Are sentences short and scannable?
- [ ] Is there appropriate use of bullet points and formatting?
- Reading level: [calculated estimate -- aim for 6th-8th grade for most businesses]

### Persuasion
- [ ] Does the copy focus on benefits over features?
- [ ] Are there emotional triggers appropriate for the audience?
- [ ] Is there urgency or scarcity used (without being manipulative)?
- [ ] Does the copy address objections?
- [ ] Is there a clear "before and after" transformation described?

### Brand Voice
- Detected tone: [professional/casual/authoritative/friendly/luxury/technical]
- Is the tone consistent across all pages?
- Does the tone match the target audience?
- Are there jarring shifts in voice?

### Grammar and Polish
- Any obvious typos or grammatical errors?
- Consistent formatting (capitalization, punctuation, style)?
- Professional quality or DIY feel?

## Step 4: CTA Analysis

For every CTA found on the site:

| CTA Text | Location | Page | Type | Grade |
|----------|----------|------|------|-------|
| [text] | [above/below fold] | [page] | [primary/secondary] | [A-F] |

### CTA Grading Criteria
- **A**: Specific, compelling, creates urgency ("Get Your Free Audit Today")
- **B**: Clear and actionable ("Schedule a Consultation")
- **C**: Generic but functional ("Contact Us", "Learn More")
- **D**: Vague or passive ("Click Here", "Submit")
- **F**: Missing, broken, or confusing

### CTA Strategy Assessment
- Is there a clear primary CTA repeated throughout the site?
- Is there a secondary CTA for visitors not ready to convert?
- Do CTAs progress logically (awareness > interest > action)?
- Are CTAs visually distinct (button styling, color contrast)?

## Step 5: Content Strategy Assessment

### Blog / Content Marketing
- Does a blog exist?
- How many posts? How often are new posts published?
- Quality of posts (depth, originality, SEO optimization)?
- Are posts relevant to the target audience?
- Do posts have CTAs or lead magnets?
- Are posts shared on social media?

### Social Proof
- [ ] Customer testimonials present?
- [ ] Are testimonials specific (include results, full names, photos)?
- [ ] Case studies available?
- [ ] Client logos displayed?
- [ ] Review scores shown (Google, Yelp, industry-specific)?
- [ ] Awards or certifications displayed?
- [ ] Media mentions or press coverage?
- [ ] Numbers/stats (customers served, years in business)?

### Trust Building Content
- [ ] Team page with real photos and bios?
- [ ] Company story / origin / mission?
- [ ] Physical address shown?
- [ ] Phone number prominently displayed?
- [ ] Guarantees or warranties stated?
- [ ] Privacy policy and terms present?
- [ ] Industry certifications or accreditations?

## Step 6: Messaging Gaps Analysis

Identify what's MISSING from the content:
- Questions a prospect would have that aren't answered
- Objections that aren't addressed
- Stages of the buyer journey not represented
- Competitor claims not countered
- Emotional needs not met

## Step 7: Score and Report

Calculate the content score out of 100:

| Category | Weight | Max Points |
|----------|--------|-----------|
| Homepage Messaging | 25% | 25 |
| Copy Quality | 20% | 20 |
| CTA Effectiveness | 20% | 20 |
| Social Proof & Trust | 15% | 15 |
| Content Strategy | 10% | 10 |
| Brand Voice | 10% | 10 |

### Output Report

```
====================================================
       CONTENT & MESSAGING AUDIT
       [Business Name]
       [URL]
       [Date]
====================================================

CONTENT SCORE: [X]/100

CATEGORY BREAKDOWN
  Homepage Messaging:   [X]/25   [status]
  Copy Quality:         [X]/20   [status]
  CTA Effectiveness:    [X]/20   [status]
  Social Proof & Trust: [X]/15   [status]
  Content Strategy:     [X]/10   [status]
  Brand Voice:          [X]/10   [status]

MESSAGING SNAPSHOT
  Headline:             "[actual headline]"
  Headline Grade:       [A-F]
  UVP:                  [stated/implied/missing]
  5-Second Clarity:     [pass/fail]
  Brand Voice:          [detected tone]

CRITICAL ISSUES
  1. [Issue] -- [Impact] -- [Recommended fix]
  2. ...

CTA AUDIT
  [Table of all CTAs with grades]

MISSING CONTENT
  1. [Content gap] -- [Why it matters]
  2. ...

SOCIAL PROOF INVENTORY
  Testimonials:    [count] -- [quality: weak/moderate/strong]
  Case Studies:    [count]
  Client Logos:    [count]
  Reviews:         [shown/not shown]
  Awards:          [count]

TOP RECOMMENDATIONS
  1. [Highest impact content change]
  2. [Second highest]
  3. [Third]
  4. [Fourth]
  5. [Fifth]

REWRITE SUGGESTIONS
  Current: "[existing weak copy]"
  Suggested: "[improved version]"

  Current: "[existing weak CTA]"
  Suggested: "[improved version]"
```

Save the report to `./audits/content-[domain]-[date].md`.
