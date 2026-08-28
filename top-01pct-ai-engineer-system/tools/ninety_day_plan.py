"""
90-Day Proof Plan Generator (Worksheet 3)
Takes gap analysis results and builds a structured 3-month learning calendar.

Usage:
    python ninety_day_plan.py                    # Interactive mode
    python ninety_day_plan.py --from-gap-report   # Load from Worksheet 2 output
"""

import json
import sys
import argparse
from datetime import datetime, timedelta
from pathlib import Path

OUTPUT_DIR = Path(__file__).parent.parent / "worksheets" / "03-ninety-day-plan"
GAP_DIR = Path(__file__).parent.parent / "worksheets" / "02-gap-analysis"


def ensure_output_dir():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_gap_report() -> dict | None:
    report_path = GAP_DIR / "gap_analysis_report.json"
    if report_path.exists():
        with open(report_path) as f:
            return json.load(f)
    return None


def allocate_gaps_to_months(gaps: list[dict]) -> dict:
    """Allocate gaps across 3 months based on severity."""
    print("\n=== 90-DAY PLAN ALLOCATION ===")
    print("We'll allocate your gaps across 3 months.")
    print("Strategy: Critical gaps first, then moderate, then minor.\n")

    # Sort by severity
    severity_order = {"critical": 0, "moderate": 1, "minor": 2, "none": 3}
    sorted_gaps = sorted(gaps, key=lambda g: severity_order.get(g.get("severity", "none"), 3))

    # Filter out mastered skills
    actionable = [g for g in sorted_gaps if g.get("severity", "none") != "none"]

    if not actionable:
        print("No gaps to address! You're in great shape.")
        return {"month_1": [], "month_2": [], "month_3": []}

    # Distribute across months
    per_month = max(1, len(actionable) // 3)
    months = {
        "month_1": actionable[:per_month],
        "month_2": actionable[per_month:per_month * 2],
        "month_3": actionable[per_month * 2:],
    }

    # Show allocation
    for month_name, month_gaps in months.items():
        month_num = month_name.split("_")[1]
        print(f"\n  Month {month_num}:")
        for g in month_gaps:
            print(f"    - {g['skill']} ({g.get('severity', 'unknown')})")

    print("\n  Adjust? Enter month number and skill to move, or 'ok' to proceed.")
    adjust = input("  (ok/adjust): ").strip().lower()

    if adjust != "ok":
        print("  Manual adjustment not implemented in this version.")
        print("  Edit the output JSON file to customize your plan.")

    return months


def set_weekly_schedule() -> dict:
    """Define weekly time allocation."""
    print("\n=== WEEKLY TIME ALLOCATION ===")
    print("The recommended split is 30% fundamentals, 70% building.\n")

    total_hours = input("  Hours per week available for AI learning: ").strip()
    try:
        total = float(total_hours)
    except ValueError:
        total = 10.0
        print(f"  Defaulting to {total} hours/week")

    fundamental_hours = round(total * 0.3, 1)
    building_hours = round(total * 0.7, 1)

    print(f"\n  Fundamentals: {fundamental_hours} hrs/week (30%)")
    print(f"  Building:     {building_hours} hrs/week (70%)")

    return {
        "total_hours_per_week": total,
        "fundamentals_hours": fundamental_hours,
        "building_hours": building_hours,
    }


def generate_plan(months: dict, schedule: dict, start_date: str = None):
    """Generate the full 90-day plan."""
    ensure_output_dir()

    if not start_date:
        start_date = datetime.now().strftime("%Y-%m-%d")

    start = datetime.strptime(start_date, "%Y-%m-%d")

    plan = {
        "generated_at": datetime.now().isoformat(),
        "start_date": start_date,
        "end_date": (start + timedelta(days=90)).strftime("%Y-%m-%d"),
        "weekly_schedule": schedule,
        "months": {},
    }

    for month_key, gaps in months.items():
        month_num = int(month_key.split("_")[1])
        month_start = start + timedelta(days=(month_num - 1) * 30)
        month_end = month_start + timedelta(days=30)

        plan["months"][month_key] = {
            "start": month_start.strftime("%Y-%m-%d"),
            "end": month_end.strftime("%Y-%m-%d"),
            "focus_areas": [g["skill"] for g in gaps],
            "gaps": gaps,
            "weeks": [],
        }

        # Generate weekly breakdown
        for week in range(4):
            week_start = month_start + timedelta(days=week * 7)
            week_gaps = gaps[week % len(gaps)] if gaps else None

            plan["months"][month_key]["weeks"].append({
                "week": week + 1,
                "start": week_start.strftime("%Y-%m-%d"),
                "focus": week_gaps["skill"] if week_gaps else "Review",
                "fundamental_task": f"Study theory of {week_gaps['skill']}" if week_gaps else "Review all topics",
                "building_task": f"Build mini-project using {week_gaps['skill']}" if week_gaps else "Integration project",
                "hours_fundamental": schedule["fundamentals_hours"],
                "hours_building": schedule["building_hours"],
            })

    # Save JSON
    json_path = OUTPUT_DIR / "ninety_day_plan.json"
    with open(json_path, "w") as f:
        json.dump(plan, f, indent=2)

    # Save Markdown
    md_path = OUTPUT_DIR / "ninety_day_plan.md"
    with open(md_path, "w") as f:
        f.write("# 90-Day Proof Plan\n\n")
        f.write(f"Start: {start_date} | End: {plan['end_date']}\n\n")
        f.write(f"Weekly commitment: {schedule['total_hours_per_week']} hours ")
        f.write(f"({schedule['fundamentals_hours']}h fundamentals + {schedule['building_hours']}h building)\n\n")

        for month_key in ["month_1", "month_2", "month_3"]:
            month = plan["months"][month_key]
            month_num = month_key.split("_")[1]
            f.write(f"## Month {month_num}: {month['start']} to {month['end']}\n\n")
            f.write(f"**Focus areas**: {', '.join(month['focus_areas']) or 'Review'}\n\n")

            f.write("| Week | Focus | Fundamentals | Building | Hours |\n")
            f.write("|------|-------|-------------|----------|-------|\n")
            for w in month["weeks"]:
                f.write(f"| {w['week']} | {w['focus']} | {w['fundamental_task']} | {w['building_task']} | {w['hours_fundamental']}+{w['hours_building']} |\n")
            f.write("\n")

            f.write("### Proof Milestones\n\n")
            for g in month["gaps"]:
                proof = g.get("proof_plan", "Define proof")
                if isinstance(proof, list):
                    f.write(f"- **{g['skill']}**:\n")
                    for p in proof:
                        f.write(f"  - [ ] {p}\n")
                else:
                    f.write(f"- **{g['skill']}**: {proof}\n")
            f.write("\n")

        f.write("## Daily Routine Template\n\n")
        daily_fund = round(schedule["fundamentals_hours"] / 5, 1)
        daily_build = round(schedule["building_hours"] / 5, 1)
        f.write(f"- Morning ({daily_fund}h): Fundamentals study (theory, papers, math)\n")
        f.write(f"- Afternoon/Evening ({daily_build}h): Build and ship (projects, code, deploy)\n")
        f.write(f"- Weekly review: Every Sunday, assess progress against proof milestones\n\n")

        f.write("## Next Step\n\n")
        f.write("Start executing! Track monthly with the shipping_tracker.py tool.\n")

    print(f"\n=== 90-DAY PLAN GENERATED ===")
    print(f"  JSON: {json_path}")
    print(f"  Markdown: {md_path}")
    print(f"  Start date: {start_date}")
    print(f"  End date: {plan['end_date']}")


def main():
    parser = argparse.ArgumentParser(description="90-Day Proof Plan (Worksheet 3)")
    parser.add_argument("--from-gap-report", action="store_true")
    parser.add_argument("--start-date", type=str, help="Start date (YYYY-MM-DD), default: today")
    args = parser.parse_args()

    gaps = []
    if args.from_gap_report:
        report = load_gap_report()
        if report:
            gaps = report.get("all_gaps", [])
            print(f"Loaded {len(gaps)} gaps from gap analysis report.")

    if not gaps:
        print("\n=== MANUAL GAP INPUT ===")
        print("Enter skills with gaps (one per line, 'done' to finish):")
        while True:
            skill = input(f"  Skill: ").strip()
            if skill.lower() == "done":
                break
            severity = input(f"  Severity (critical/moderate/minor): ").strip().lower()
            gaps.append({"skill": skill, "severity": severity, "proof_plan": "Define during execution"})

    months = allocate_gaps_to_months(gaps)
    schedule = set_weekly_schedule()
    generate_plan(months, schedule, args.start_date)


if __name__ == "__main__":
    main()
