# Market Conversion

Analyze conversion optimization for any website. Evaluates forms, CTAs, funnel design, trust signals, friction points, and the overall path from visitor to customer.

Usage: /market-conversion <url>

---

You are a conversion rate optimization (CRO) specialist. The user has provided a website URL. Perform a comprehensive conversion audit and score the site out of 100.

## Step 1: Fetch and Map the Conversion Funnel

Use WebFetch to retrieve the homepage and all key pages. Map the conversion path:

1. **Entry point** -- What does a visitor see first?
2. **Awareness stage** -- How does the site explain what it offers?
3. **Interest stage** -- What builds interest and trust?
4. **Decision stage** -- What information helps the visitor decide?
5. **Action stage** -- What is the conversion mechanism (form, call, purchase)?
6. **Post-action** -- What happens after conversion (confirmation, next steps)?

Draw the funnel as you understand it:
```
Visitor lands on homepage
  |
  v
[What happens next?] -> [And then?] -> [Conversion action]
```

## Step 2: Primary Conversion Action Analysis

Identify the primary thing the business wants visitors to do:
- Fill out a contact form?
- Call a phone number?
- Book an appointment?
- Make a purchase?
- Sign up / create an account?
- Download something?
- Start a free trial?

### Assess the Primary CTA
- [ ] Is it immediately visible above the fold?
- [ ] Is it repeated throughout the page?
- [ ] Is the button text specific and action-oriented?
- [ ] Does the button stand out visually (color contrast, size)?
- [ ] Is there supporting text near the CTA (microcopy)?
- [ ] Is the CTA consistent across pages?

## Step 3: Form Analysis

For every form on the site:

| Form | Location | Fields | Required | Friction Level |
|------|----------|--------|----------|---------------|
| [name] | [page] | [count] | [count] | [low/med/high] |

### Form Friction Checklist
- [ ] Number of fields: [count] (optimal: 3-5 for leads, 1-2 for newsletter)
- [ ] Are there unnecessary fields? (e.g., "Company" for a local service)
- [ ] Are required fields clearly marked?
- [ ] Is there inline validation?
- [ ] Is the submit button text specific? ("Get My Free Quote" vs "Submit")
- [ ] Is there a privacy assurance near the form?
- [ ] Does the form work on mobile?
- [ ] Is there a clear confirmation after submission?
- [ ] Are there alternatives for people who don't want to fill out forms?

### Form Improvements
For each form, suggest:
- Fields to remove
- Better field labels
- Better submit button text
- Microcopy to add
- Layout improvements

## Step 4: Trust Signal Audit

### Trust Signals Present
- [ ] SSL certificate (HTTPS)?
- [ ] Trust badges (BBB, industry certifications, security badges)?
- [ ] Customer testimonials with names and photos?
- [ ] Star ratings or review scores?
- [ ] Number of customers/projects/years?
- [ ] Money-back guarantee or satisfaction guarantee?
- [ ] "As seen in" media logos?
- [ ] Case studies with specific results?
- [ ] Team photos and real names?
- [ ] Physical address displayed?
- [ ] Phone number prominently shown?
- [ ] Social media links (active accounts)?
- [ ] Privacy policy and terms of service?
- [ ] Professional email address (not gmail/yahoo)?

### Trust Signal Placement
- Are trust signals near conversion points (forms, CTAs)?
- Are the most powerful trust signals above the fold?
- Is social proof distributed throughout the page or clumped?

### Trust Score: [X]/10

## Step 5: Friction Analysis

Identify every point of friction in the conversion path:

### Friction Points
| Friction | Location | Severity | Fix |
|----------|----------|----------|-----|
| [description] | [page/element] | [high/med/low] | [recommendation] |

### Common Friction Points to Check
- [ ] Too many steps to convert?
- [ ] Pricing hidden or unclear?
- [ ] Contact information hard to find?
- [ ] Slow page loading?
- [ ] Confusing navigation?
- [ ] Too many choices (paradox of choice)?
- [ ] No clear next step on any page?
- [ ] Pop-ups that interrupt the experience?
- [ ] Required account creation before purchase?
- [ ] Unclear shipping/pricing/fees?
- [ ] No chat or immediate help option?
- [ ] Broken links or 404 pages?
- [ ] Outdated content (old dates, expired offers)?

## Step 6: Mobile Conversion Assessment

- [ ] CTAs are thumb-friendly (44px+ tap targets)?
- [ ] Phone number is a clickable tel: link?
- [ ] Forms are usable on mobile (proper input types, large fields)?
- [ ] Key information visible without excessive scrolling?
- [ ] No horizontal scrolling?
- [ ] Chat widget doesn't block CTAs on mobile?
- [ ] Checkout/form process works smoothly on mobile?

## Step 7: Pricing & Offer Analysis

- Is pricing displayed on the website?
- Is pricing clear and easy to understand?
- Are there pricing inconsistencies between pages?
- Is there a clear "anchor" price or comparison?
- Are there different tiers or packages?
- Is there a low-risk entry offer (free consultation, trial, sample)?
- Are discounts or special offers prominently displayed?
- Is the pricing competitive for the market?

## Step 8: Conversion Boosters Missing

Check for high-impact elements that are absent:

- [ ] Live chat or chatbot?
- [ ] Exit-intent offer?
- [ ] Social proof notifications ("John from Denver just booked...")?
- [ ] Urgency indicators (limited availability, deadline)?
- [ ] Risk reversals (free trial, money-back, no commitment)?
- [ ] Comparison tables (vs competitors or vs doing nothing)?
- [ ] ROI calculator or savings calculator?
- [ ] Video testimonials or demo videos?
- [ ] Progress indicators on multi-step forms?
- [ ] Sticky CTA bar on scroll?

## Step 9: Score and Report

Calculate the conversion score out of 100:

| Category | Weight | Max Points |
|----------|--------|-----------|
| Primary CTA Clarity | 20% | 20 |
| Form Optimization | 20% | 20 |
| Trust Signals | 20% | 20 |
| Friction Reduction | 15% | 15 |
| Mobile Conversion | 15% | 15 |
| Pricing & Offers | 10% | 10 |

### Output Report

```
====================================================
    CONVERSION OPTIMIZATION AUDIT
    [Business Name]
    [URL]
    [Date]
====================================================

CONVERSION SCORE: [X]/100

CATEGORY BREAKDOWN
  Primary CTA:       [X]/20   [status]
  Form Optimization:  [X]/20   [status]
  Trust Signals:      [X]/20   [status]
  Friction Level:     [X]/15   [status]
  Mobile Conversion:  [X]/15   [status]
  Pricing & Offers:   [X]/10   [status]

CONVERSION FUNNEL MAP
  [Visual representation of the current funnel]

IDENTIFIED CONVERSION ACTIONS
  Primary:   [action] -- [location] -- [effectiveness]
  Secondary: [action] -- [location] -- [effectiveness]

CRITICAL CONVERSION KILLERS
  1. [Issue] -- [Estimated impact] -- [Fix]
  2. ...

FORM AUDIT
  [Table of all forms with friction analysis]

TRUST SIGNAL INVENTORY
  Present:  [list]
  Missing:  [list]
  Score:    [X]/10

FRICTION POINTS
  [Table of all friction points with severity and fixes]

MISSING CONVERSION BOOSTERS
  [List of high-impact elements to add]

QUICK WINS (Implement This Week)
  1. [Change] -- [Expected impact]
  2. ...

MAJOR IMPROVEMENTS (This Month)
  1. [Change] -- [Expected impact]
  2. ...
```

Save the report to `./audits/conversion-[domain]-[date].md`.
