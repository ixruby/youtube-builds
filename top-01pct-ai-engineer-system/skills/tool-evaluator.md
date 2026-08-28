# Tool Evaluator Skill

## Trigger
When the user asks to "evaluate a tool", "should I learn X", "is X worth it", "compare X vs Y", or "should I use X or Y".

## Workflow

### Step 1: Gather Context
Ask:
1. What tool/framework are you evaluating?
2. What problem are you trying to solve with it?
3. What's your current solution (if any)?

### Step 2: Evaluate Against Criteria
Score the tool 1-10 on each criterion:

1. **Problem-Solution Fit**: Does it solve a problem you actually have right now?
2. **Learning Curve vs. Payoff**: Is the investment worth the return?
3. **Production Readiness**: Is it battle-tested or still experimental?
4. **Community/Ecosystem**: Active community? Good docs? Growing adoption?
5. **Longevity**: Will this matter in 2 years, or is it hype?
6. **Foundation Alignment**: Does learning this build foundational knowledge, or just tool-specific skills?
7. **Market Demand**: Are companies actively hiring for this skill?

### Step 3: Historical Pattern Check
- When was this tool/concept first introduced?
- What problem in AI evolution does it address?
- Is it building on proven patterns or creating new ones?
- What's the predecessor, and why was it insufficient?

### Step 4: Verdict
- Average score >= 7: **ADOPT** -- Learn it now, it's aligned with your goals
- Average score 5-6: **CONSIDER** -- Put it on your radar, revisit in 30 days
- Average score < 5: **SKIP** -- Not worth your time right now

### Step 5: Output
Generate a evaluation card:
```
TOOL: [name]
SCORE: [X]/10
VERDICT: [ADOPT/CONSIDER/SKIP]
KEY REASON: [one sentence]
LEARN BY: [if ADOPT, estimated time to proficiency]
```

## Key Principle
"Tools and frameworks come and go. Foundational understanding stays. Only adopt tools that either build your foundation or directly serve a validated market need."
