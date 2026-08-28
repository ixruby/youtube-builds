# AI Career Audit Skill

## Trigger
When the user asks to "audit my AI skills", "check my AI career", "where do I stand", "am I ready for AI jobs", "gap analysis", or "career check".

## Workflow

### Step 1: Market Intelligence
Ask the user to list 5-10 companies they want to work at. Then:
1. Search for AI/ML job postings at those companies (use WebSearch if available)
2. Extract common requirements across postings
3. Rank skills by frequency of mention
4. Identify the top 3 most in-demand project types

### Step 2: Self-Assessment
For each top skill identified, ask the user 4 questions:
1. "Can you explain [skill] to a friend without looking it up?"
2. "Can you build something with [skill] from scratch?"
3. "Have you used [skill] to solve a real problem?"
4. "Would you survive interview questions on [skill]?"

### Step 3: Gap Classification
For each "no" answer, classify the root cause:
- Never learned it
- Learned superficially (tutorial only)
- Theory without application
- Applied in toy context only

### Step 4: 90-Day Plan
Generate a structured 3-month plan:
- Month 1: Critical gaps (3+ "no" answers)
- Month 2: Moderate gaps (2 "no" answers)
- Month 3: Minor gaps (1 "no" answer)

Apply the 30/70 rule: 30% fundamentals, 70% building.

### Step 5: Output
Generate a comprehensive report with:
- Skill demand ranking with personal ratings
- Priority gaps with root causes
- 90-day calendar with weekly focus areas
- Proof milestones for each gap
- Skill stack profile (technical + non-technical)

Save the report to `worksheets/` in the project directory.

## Key Principles (from the video)
- Problem-first thinking: start with what the market needs
- 30% fundamentals, 70% building
- Every project must solve a real problem
- Build monthly, ship consistently
- The gap between notebook and production is where careers are made
- Consumption is junk food for skills; only building creates muscle
