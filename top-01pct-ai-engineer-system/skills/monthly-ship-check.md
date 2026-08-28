# Monthly Ship Check Skill

## Trigger
When the user asks to "log a project", "what did I ship", "shipping check", "monthly check-in", "streak check", or at the start of a new month.

## Workflow

### Step 1: Review Last Month
Ask:
1. What did you build/ship last month?
2. What real problem did it solve?
3. What skills did you demonstrate?
4. Where is it live? (GitHub URL, deployed URL, etc.)
5. Could someone theoretically pay for this?
6. What was your key learning?

### Step 2: Log the Entry
Save to the shipping tracker (tools/shipping_tracker.py --add or maintain a local log).

### Step 3: Streak Analysis
Show:
- Total projects shipped
- Consecutive months active
- Sellable project ratio
- Skills covered vs. gap list

### Step 4: Plan Next Month
Based on the 90-day plan and remaining gaps:
1. Suggest the next project to build
2. Ensure it addresses a gap from the plan
3. Ensure it solves a real problem
4. Set a ship date

### Step 5: Motivation Check
Remind the user:
- "Your streak is coming. The creator went 8-10 months before his first break."
- "The $20 first job turned into $2,500/month in just 4 weeks."
- "Most people quit right before their streak hits."
- "Stay in the game. Consistency beats talent."

## Output
```
MONTH: [YYYY-MM]
SHIPPED: [project name]
PROBLEM: [what it solves]
STREAK: [N months active]
NEXT TARGET: [suggested next project]
```
