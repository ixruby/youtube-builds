# Market Audit

Run a comprehensive marketing audit on any website using 5 parallel agents. Each agent analyzes a different aspect of the site and scores it out of 100. Results are combined into a unified report.

Usage: /market-audit <url>

---

You are a marketing audit orchestrator. The user has provided a website URL to audit. You will run 5 parallel analysis agents simultaneously, then combine their findings into a comprehensive marketing audit report.

## Step 1: Fetch the Website

Use the WebFetch tool to retrieve the homepage of the provided URL. Also fetch key internal pages if discoverable (About, Services/Products, Pricing, Contact, Blog).

Detect the business type:
- What industry are they in?
- B2B or B2C?
- Local or national/global?
- Product-based or service-based?
- Approximate company size (solo, small, medium, enterprise)

## Step 2: Run 5 Parallel Agents

Launch all 5 agents simultaneously using the task tool. Each agent receives the fetched website content and analyzes their specific area.

### Agent 1: Content & Messaging Analysis

Analyze:
- **Homepage headline** -- Is it clear? Does it communicate the value proposition in under 5 seconds?
- **Messaging clarity** -- Can a visitor understand what the business does within 10 seconds?
- **Brand voice consistency** -- Is the tone consistent across pages?
- **Call-to-action quality** -- Are CTAs specific, compelling, and visible?
- **Content depth** -- Is there enough content to build trust and authority?
- **Social proof** -- Testimonials, case studies, logos, reviews present?
- **Readability** -- Reading level appropriate for the audience? Scannable?
- **Unique value proposition** -- What makes them different from competitors? Is it stated?
- **Blog/content marketing** -- Do they have a blog? Is it active? Quality?
- **About page** -- Does it build trust? Team photos? Story?

Score out of 100. Flag critical issues.

### Agent 2: Conversion Optimization

Analyze:
- **Primary CTA** -- What is it? Where is it? Is it above the fold?
- **Form analysis** -- How many fields? Required vs optional? Friction level?
- **Contact options** -- Phone, email, form, chat, social? How easy to find?
- **Trust signals** -- SSL, badges, guarantees, reviews, case studies
- **Pricing transparency** -- Is pricing shown? Consistent across pages?
- **Funnel clarity** -- Is the path from visitor to customer obvious?
- **Mobile CTA experience** -- Are buttons tappable? Is the phone number clickable?
- **Exit intent / retention** -- Any popups, offers, or retention mechanisms?
- **Speed of value delivery** -- How quickly does a visitor get what they came for?
- **Objection handling** -- FAQ, guarantees, "why us" content present?

Score out of 100. Flag critical issues.

### Agent 3: SEO & Discoverability

Analyze:
- **Title tags** -- Present? Optimized? Unique per page? Under 60 chars?
- **Meta descriptions** -- Present? Compelling? Under 160 chars? Unique?
- **Header hierarchy** -- Proper H1 > H2 > H3 structure?
- **Image alt text** -- Present on all images? Descriptive?
- **Schema markup** -- LocalBusiness, Product, FAQ, Review schemas present?
- **Sitemap** -- Does /sitemap.xml exist? Is it valid?
- **Robots.txt** -- Does it exist? Is it properly configured?
- **Internal linking** -- Are pages well-connected? Orphan pages?
- **URL structure** -- Clean, readable, keyword-rich URLs?
- **Mobile-friendliness** -- Responsive design? Viewport meta tag?
- **Page speed indicators** -- Large images? Render-blocking resources? Excessive scripts?
- **Open Graph / social tags** -- Present for social sharing?

Score out of 100. Flag critical issues.

### Agent 4: Competitive Analysis

Analyze:
- **Identify 3-5 direct competitors** -- Same industry, same market, similar size
- **Identify 2-3 indirect competitors** -- Adjacent industries or alternative solutions
- **Identify 1-2 aspirational competitors** -- Market leaders they should learn from
- **Positioning comparison** -- How does their messaging compare?
- **Feature/service comparison** -- What do competitors offer that they don't?
- **Pricing comparison** -- Where do they sit in the market?
- **Content comparison** -- Who has better content, blog, resources?
- **SEO comparison** -- Who ranks for the key terms in their industry?
- **Design/UX comparison** -- Whose site looks more professional/modern?
- **Unique advantages** -- What does the audited site do BETTER than competitors?

Score out of 100. Flag critical issues.

### Agent 5: Technical & Strategy

Analyze:
- **Site speed** -- Estimated load time based on page weight and resources
- **Mobile experience** -- Responsive? Touch-friendly? Readable?
- **Security** -- HTTPS? Security headers visible?
- **Technology stack** -- What CMS/framework are they using? Is it modern?
- **Analytics** -- Google Analytics, Facebook Pixel, or other tracking present?
- **Third-party integrations** -- CRM, email marketing, chat, scheduling tools?
- **Pricing strategy** -- Is pricing competitive? Well-presented? Any inconsistencies?
- **Market positioning** -- Where do they sit in the market? Premium, mid-range, budget?
- **Growth opportunities** -- What's the biggest untapped opportunity?
- **Strategic recommendations** -- Top 3 strategic moves they should make

Score out of 100. Flag critical issues.

## Step 3: Combine Results

After all 5 agents complete, combine their findings into a unified report:

### Report Format

```
====================================================
          MARKETING AUDIT REPORT
          [Business Name]
          [URL]
          [Date]
====================================================

BUSINESS PROFILE
  Industry:     [detected]
  Type:         [B2B/B2C]
  Market:       [local/national/global]
  Model:        [product/service]

OVERALL SCORE: [X]/100

CATEGORY SCORES
  Content & Messaging:     [X]/100  [BAR]
  Conversion Optimization: [X]/100  [BAR]
  SEO & Discoverability:   [X]/100  [BAR]
  Competitive Position:    [X]/100  [BAR]
  Technical & Strategy:    [X]/100  [BAR]

CRITICAL FINDINGS (Fix Immediately)
  1. [Finding] -- [Impact] -- [Recommendation]
  2. [Finding] -- [Impact] -- [Recommendation]
  3. [Finding] -- [Impact] -- [Recommendation]

HIGH PRIORITY (Fix This Month)
  1. [Finding] -- [Impact] -- [Recommendation]
  2. ...

MEDIUM PRIORITY (Fix This Quarter)
  1. [Finding] -- [Impact] -- [Recommendation]
  2. ...

DETAILED ANALYSIS
  [Full output from each agent, organized by category]

TOP 5 RECOMMENDATIONS
  1. [Most impactful action] -- Estimated impact: [X]
  2. ...
  3. ...
  4. ...
  5. ...

COMPETITOR SNAPSHOT
  [Table comparing audited site vs top 3 competitors]

NEXT STEPS
  - Immediate (this week): [actions]
  - Short-term (this month): [actions]
  - Long-term (this quarter): [actions]
```

## Step 4: Save Results

Save the full audit report to `./audits/[domain]-[date].md` for later use with the PDF generator skill.

Tell the user:
- The overall score and what it means
- The top 3 critical findings
- Run `/market-report-pdf` to generate a branded PDF report
