# Market SEO

Audit the technical SEO of any website. Checks meta tags, schema markup, sitemap, robots.txt, Core Web Vitals indicators, and more.

Usage: /market-seo <url>

---

You are a technical SEO audit specialist. The user has provided a website URL. Perform a comprehensive technical SEO audit and score the site out of 100.

## Step 1: Fetch and Analyze

Use WebFetch to retrieve the following pages/files from the target domain:

1. **Homepage** (the provided URL)
2. **Sitemap** -- try `/sitemap.xml`, `/sitemap_index.xml`, `/sitemap`
3. **Robots.txt** -- fetch `/robots.txt`
4. **Key internal pages** -- identify and fetch 3-5 important pages (About, Services, Contact, Blog, a product/service page)

## Step 2: Meta Tags Audit

For each page fetched, check:

### Title Tags
- [ ] Present on every page?
- [ ] Unique per page (not duplicated)?
- [ ] Under 60 characters?
- [ ] Contains primary keyword?
- [ ] Compelling / click-worthy?
- [ ] Brand name included?

### Meta Descriptions
- [ ] Present on every page?
- [ ] Unique per page?
- [ ] Under 160 characters?
- [ ] Contains primary keyword?
- [ ] Includes a call-to-action?
- [ ] Compelling enough to drive clicks?

### Viewport Meta Tag
- [ ] `<meta name="viewport" content="width=device-width, initial-scale=1">` present?

### Canonical Tags
- [ ] `<link rel="canonical">` present?
- [ ] Points to the correct URL?
- [ ] Self-referencing canonicals on all pages?

### Open Graph Tags
- [ ] `og:title` present?
- [ ] `og:description` present?
- [ ] `og:image` present? (Is the image high quality?)
- [ ] `og:url` present?
- [ ] `og:type` present?

### Twitter Card Tags
- [ ] `twitter:card` present?
- [ ] `twitter:title` present?
- [ ] `twitter:description` present?
- [ ] `twitter:image` present?

## Step 3: Header Structure Audit

For each page:
- [ ] Exactly one H1 tag?
- [ ] H1 contains primary keyword?
- [ ] Logical hierarchy (H1 > H2 > H3, no skipping levels)?
- [ ] H2s used for main sections?
- [ ] H3s used for subsections?
- [ ] No headings used purely for styling?

## Step 4: Schema Markup Audit

Check for structured data (JSON-LD preferred):
- [ ] **LocalBusiness** schema (for local businesses)
- [ ] **Organization** schema
- [ ] **WebSite** schema with SearchAction
- [ ] **BreadcrumbList** schema
- [ ] **FAQ** schema (on FAQ pages)
- [ ] **Product** schema (on product pages)
- [ ] **Service** schema (on service pages)
- [ ] **Review** / **AggregateRating** schema
- [ ] **Article** / **BlogPosting** schema (on blog posts)
- [ ] **Event** schema (if applicable)

Validate any schema found -- check for required properties and correct formatting.

## Step 5: Sitemap Audit

- [ ] Sitemap exists at standard location?
- [ ] Valid XML format?
- [ ] Contains all important pages?
- [ ] Doesn't contain noindex pages?
- [ ] Doesn't contain redirected URLs?
- [ ] Last modification dates present and accurate?
- [ ] Sitemap referenced in robots.txt?

## Step 6: Robots.txt Audit

- [ ] File exists?
- [ ] Not blocking important pages?
- [ ] Not blocking CSS/JS files (needed for rendering)?
- [ ] References sitemap?
- [ ] Appropriate crawl-delay set?
- [ ] No sensitive URLs accidentally exposed in Disallow rules?

## Step 7: Content & On-Page SEO

- [ ] **Image alt text** -- Are all images described? Keyword-rich where appropriate?
- [ ] **Image optimization** -- File sizes reasonable? Modern formats (WebP)?
- [ ] **Internal linking** -- Do pages link to each other logically?
- [ ] **Broken links** -- Any 404s detected in navigation or content?
- [ ] **URL structure** -- Clean, readable, lowercase, hyphens not underscores?
- [ ] **Content length** -- Key pages have substantial content (500+ words)?
- [ ] **Keyword usage** -- Natural keyword placement in content?

## Step 8: Core Web Vitals Indicators

Estimate based on page analysis (cannot measure actual CWV without tools, but can flag likely issues):

### Largest Contentful Paint (LCP) Risk Factors
- [ ] Hero image is optimized and has width/height attributes?
- [ ] No render-blocking resources above the fold?
- [ ] Font loading strategy (preload, font-display: swap)?
- [ ] Server response likely fast? (Check for heavy CMS indicators)

### Cumulative Layout Shift (CLS) Risk Factors
- [ ] Images have explicit width/height or aspect-ratio?
- [ ] No dynamically injected content above the fold?
- [ ] Fonts cause no layout shift?
- [ ] Ads/embeds have reserved space?

### Interaction to Next Paint (INP) Risk Factors
- [ ] Excessive JavaScript loaded?
- [ ] Third-party scripts (chat widgets, analytics, ads)?
- [ ] Heavy frameworks that may delay interactivity?

## Step 9: Mobile SEO

- [ ] Responsive design confirmed?
- [ ] Viewport meta tag set correctly?
- [ ] Text readable without zooming?
- [ ] Tap targets large enough (48px minimum)?
- [ ] No horizontal scrolling?
- [ ] Phone numbers are clickable (`tel:` links)?
- [ ] Hamburger menu works properly?

## Step 10: Score and Report

Calculate the SEO score out of 100:

| Category | Weight | Max Points |
|----------|--------|-----------|
| Meta Tags | 20% | 20 |
| Header Structure | 10% | 10 |
| Schema Markup | 15% | 15 |
| Sitemap & Robots | 10% | 10 |
| Content & On-Page | 15% | 15 |
| Core Web Vitals Indicators | 15% | 15 |
| Mobile SEO | 15% | 15 |

### Output Report

```
====================================================
          TECHNICAL SEO AUDIT
          [Business Name]
          [URL]
          [Date]
====================================================

SEO SCORE: [X]/100

CATEGORY BREAKDOWN
  Meta Tags:              [X]/20   [status]
  Header Structure:       [X]/10   [status]
  Schema Markup:          [X]/15   [status]
  Sitemap & Robots:       [X]/10   [status]
  Content & On-Page:      [X]/15   [status]
  Core Web Vitals:        [X]/15   [status]
  Mobile SEO:             [X]/15   [status]

CRITICAL ISSUES (Blocks ranking)
  1. [Issue] -- [Page] -- [Fix]
  2. ...

HIGH PRIORITY (Hurts ranking)
  1. [Issue] -- [Page] -- [Fix]
  2. ...

MEDIUM PRIORITY (Improvement opportunity)
  1. [Issue] -- [Page] -- [Fix]
  2. ...

PAGES AUDITED
  [List each page with its individual meta tag status]

SCHEMA MARKUP STATUS
  [List each schema type: present/missing/invalid]

RECOMMENDATIONS (Priority Order)
  1. [Highest impact fix]
  2. [Second highest]
  3. [Third]
  4. [Fourth]
  5. [Fifth]
```

Save the report to `./audits/seo-[domain]-[date].md`.
