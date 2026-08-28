"""
Master Runner: Execute all 6 worksheets in sequence.

Usage:
    python run_all.py           # Run all worksheets interactively
    python run_all.py --demo    # Run with demo data to see outputs
    python run_all.py --status  # Check which worksheets are completed
"""

import argparse
import subprocess
import sys
from pathlib import Path

TOOLS_DIR = Path(__file__).parent
WORKSHEETS_DIR = TOOLS_DIR.parent / "worksheets"

WORKSHEETS = [
    {
        "num": 1,
        "name": "Market Intelligence",
        "script": "market_intelligence.py",
        "output_dir": "01-market-intelligence",
        "description": "Research 10-20 companies, extract hiring patterns, spot in-demand skills",
    },
    {
        "num": 2,
        "name": "Gap Analysis",
        "script": "gap_analysis.py",
        "output_dir": "02-gap-analysis",
        "description": "Deep self-assessment: 4 questions per skill, root cause analysis",
    },
    {
        "num": 3,
        "name": "90-Day Proof Plan",
        "script": "ninety_day_plan.py",
        "output_dir": "03-ninety-day-plan",
        "description": "Build a 3-month calendar with weekly goals and proof milestones",
    },
    {
        "num": 4,
        "name": "Skill Stack Builder",
        "script": "skill_stack_builder.py",
        "output_dir": "04-skill-stack",
        "description": "Audit technical + non-technical skills, find your unique combination",
    },
    {
        "num": 5,
        "name": "Monthly Shipping Tracker",
        "script": "shipping_tracker.py",
        "output_dir": "05-shipping-tracker",
        "description": "Track monthly project shipments, maintain your streak",
    },
    {
        "num": 6,
        "name": "Thinking Framework",
        "script": "thinking_framework.py",
        "output_dir": "06-thinking-framework",
        "description": "Build your personal operating system / mental models",
    },
]


def check_status():
    """Check which worksheets have been completed."""
    print("\n=== WORKSHEET STATUS ===\n")

    for ws in WORKSHEETS:
        output_path = WORKSHEETS_DIR / ws["output_dir"]
        has_output = output_path.exists() and any(output_path.iterdir()) if output_path.exists() else False
        status = "DONE" if has_output else "TODO"
        icon = "[x]" if has_output else "[ ]"
        print(f"  {icon} Worksheet {ws['num']}: {ws['name']}")
        print(f"      {ws['description']}")
        if has_output:
            files = list(output_path.iterdir())
            for f in files:
                print(f"      -> {f.name}")
        print()

    completed = sum(1 for ws in WORKSHEETS if (WORKSHEETS_DIR / ws["output_dir"]).exists())
    print(f"  Progress: {completed}/6 worksheets completed")

    if completed == 0:
        print("\n  Start with: python run_all.py")
        print("  Or run individual: python market_intelligence.py")
    elif completed < 6:
        next_ws = WORKSHEETS[completed]
        print(f"\n  Next up: Worksheet {next_ws['num']} - {next_ws['name']}")
        print(f"  Run: python {next_ws['script']}")


def run_worksheet(ws: dict, demo: bool = False):
    """Run a single worksheet."""
    print(f"\n{'='*60}")
    print(f"  WORKSHEET {ws['num']}: {ws['name'].upper()}")
    print(f"  {ws['description']}")
    print(f"{'='*60}")

    script_path = TOOLS_DIR / ws["script"]
    cmd = [sys.executable, str(script_path)]

    if demo and ws["num"] == 1:
        cmd.append("--demo")
    elif ws["num"] == 2 and not demo:
        # Try to chain from worksheet 1
        market_report = WORKSHEETS_DIR / "01-market-intelligence" / "market_intelligence_report.json"
        if market_report.exists():
            cmd.append("--from-market-report")
    elif ws["num"] == 3 and not demo:
        gap_report = WORKSHEETS_DIR / "02-gap-analysis" / "gap_analysis_report.json"
        if gap_report.exists():
            cmd.append("--from-gap-report")
    elif ws["num"] == 5:
        cmd.append("--status")
    elif ws["num"] == 6:
        framework = WORKSHEETS_DIR / "06-thinking-framework" / "personal_os.json"
        if not framework.exists():
            cmd.append("--init")

    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"\n  Worksheet {ws['num']} encountered an error: {e}")
    except KeyboardInterrupt:
        print(f"\n  Skipping worksheet {ws['num']}...")


def main():
    parser = argparse.ArgumentParser(description="Master Runner: All 6 Worksheets")
    parser.add_argument("--demo", action="store_true", help="Run with demo data")
    parser.add_argument("--status", action="store_true", help="Check completion status")
    parser.add_argument("--worksheet", type=int, help="Run a specific worksheet (1-6)")
    args = parser.parse_args()

    if args.status:
        check_status()
        return

    if args.worksheet:
        if 1 <= args.worksheet <= 6:
            run_worksheet(WORKSHEETS[args.worksheet - 1], args.demo)
        else:
            print("Worksheet must be 1-6")
        return

    print("\n" + "=" * 60)
    print("  TOP 0.1% AI ENGINEER SYSTEM")
    print("  6-Step Worksheet System")
    print("=" * 60)
    print("\n  This will walk you through all 6 worksheets.")
    print("  Each builds on the previous one.")
    print("  Take your time -- this is your career roadmap.\n")

    proceed = input("  Ready to start? (y/n): ").strip().lower()
    if proceed != "y":
        print("  Run with --status to see progress, or --worksheet N for a specific one.")
        return

    for ws in WORKSHEETS:
        run_worksheet(ws, args.demo)

        if ws["num"] < 6:
            cont = input(f"\n  Continue to Worksheet {ws['num'] + 1}? (y/n): ").strip().lower()
            if cont != "y":
                print(f"  Paused. Resume with: python run_all.py --worksheet {ws['num'] + 1}")
                break

    print("\n" + "=" * 60)
    print("  ALL WORKSHEETS COMPLETE")
    print("  Now stop consuming and start BUILDING.")
    print("  Your streak is coming. Stay in the game.")
    print("=" * 60)


if __name__ == "__main__":
    main()
