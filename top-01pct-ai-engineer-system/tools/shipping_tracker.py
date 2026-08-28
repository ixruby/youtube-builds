"""
Monthly Shipping Tracker (Worksheet 5)
Track monthly project shipments to stay in the game long enough for your streak.

Usage:
    python shipping_tracker.py                 # View current tracker
    python shipping_tracker.py --add           # Add a new monthly entry
    python shipping_tracker.py --status        # Show streak status
"""

import json
import sys
import argparse
from datetime import datetime
from pathlib import Path

OUTPUT_DIR = Path(__file__).parent.parent / "worksheets" / "05-shipping-tracker"
TRACKER_FILE = OUTPUT_DIR / "shipping_log.json"


def ensure_output_dir():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_tracker() -> dict:
    """Load existing tracker or create new one."""
    if TRACKER_FILE.exists():
        with open(TRACKER_FILE) as f:
            return json.load(f)
    return {
        "created_at": datetime.now().isoformat(),
        "entries": [],
        "streak_months": 0,
    }


def save_tracker(tracker: dict):
    """Save tracker to disk."""
    ensure_output_dir()
    with open(TRACKER_FILE, "w") as f:
        json.dump(tracker, f, indent=2)


def add_entry(tracker: dict) -> dict:
    """Add a new monthly shipping entry."""
    print("\n=== LOG A SHIPPED PROJECT ===\n")

    month = input("  Month (YYYY-MM, default: current): ").strip()
    if not month:
        month = datetime.now().strftime("%Y-%m")

    project_name = input("  Project name: ").strip()
    problem_solved = input("  What real problem does it solve? ").strip()
    skills_used = input("  Skills demonstrated (comma-separated): ").strip()
    shipped_where = input("  Where is it shipped? (GitHub/deployed URL/etc): ").strip()
    could_sell = input("  Could this theoretically be sold? (y/n): ").strip().lower() == "y"
    learnings = input("  Key learning from this project: ").strip()

    entry = {
        "month": month,
        "project_name": project_name,
        "problem_solved": problem_solved,
        "skills_demonstrated": [s.strip() for s in skills_used.split(",")],
        "shipped_to": shipped_where,
        "sellable": could_sell,
        "key_learning": learnings,
        "logged_at": datetime.now().isoformat(),
    }

    tracker["entries"].append(entry)

    # Update streak
    months_with_entries = set(e["month"] for e in tracker["entries"])
    tracker["streak_months"] = len(months_with_entries)

    save_tracker(tracker)
    print(f"\n  Logged! Total shipped projects: {len(tracker['entries'])}")
    print(f"  Active months: {tracker['streak_months']}")

    return tracker


def show_status(tracker: dict):
    """Display current shipping status and streak."""
    entries = tracker.get("entries", [])

    print("\n=== SHIPPING TRACKER STATUS ===\n")
    print(f"  Total projects shipped: {len(entries)}")
    print(f"  Active months: {tracker.get('streak_months', 0)}")

    if not entries:
        print("\n  No projects shipped yet. Start building!")
        print("  Remember: Your streak is coming. Just ship consistently.")
        return

    print("\n  Timeline:")
    print(f"  {'Month':<10} {'Project':<30} {'Sellable?':<10}")
    print(f"  {'-'*10} {'-'*30} {'-'*10}")

    for e in sorted(entries, key=lambda x: x["month"]):
        sellable = "Yes" if e.get("sellable") else "No"
        print(f"  {e['month']:<10} {e['project_name'][:30]:<30} {sellable:<10}")

    # Motivation
    sellable_count = sum(1 for e in entries if e.get("sellable"))
    print(f"\n  Sellable projects: {sellable_count}/{len(entries)}")

    if len(entries) < 3:
        print("\n  Keep going! The first few months are the hardest.")
        print("  Remember: The creator went 8-10 months before his streak hit.")
    elif len(entries) < 6:
        print("\n  Building momentum! You're in the discipline phase.")
        print("  Streaks don't come from talent; they come from consistency.")
    else:
        print("\n  You're in the zone. Your streak is either here or imminent.")
        print("  Don't stop now. This is where most people quit.")


def generate_markdown(tracker: dict):
    """Generate a Markdown view of the tracker."""
    ensure_output_dir()
    md_path = OUTPUT_DIR / "shipping_tracker.md"

    with open(md_path, "w") as f:
        f.write("# Monthly Shipping Tracker\n\n")
        f.write(f"Total shipped: {len(tracker.get('entries', []))}\n")
        f.write(f"Active months: {tracker.get('streak_months', 0)}\n\n")

        f.write("| Month | Project | Problem Solved | Skills | Sellable |\n")
        f.write("|-------|---------|---------------|--------|----------|\n")

        for e in sorted(tracker.get("entries", []), key=lambda x: x["month"]):
            skills = ", ".join(e.get("skills_demonstrated", []))
            sellable = "Yes" if e.get("sellable") else "No"
            f.write(f"| {e['month']} | {e['project_name']} | {e['problem_solved'][:40]} | {skills[:30]} | {sellable} |\n")

        f.write("\n## Key Learnings\n\n")
        for e in tracker.get("entries", []):
            if e.get("key_learning"):
                f.write(f"- **{e['month']} ({e['project_name']})**: {e['key_learning']}\n")

    print(f"  Markdown saved: {md_path}")


def main():
    parser = argparse.ArgumentParser(description="Monthly Shipping Tracker (Worksheet 5)")
    parser.add_argument("--add", action="store_true", help="Add a new shipped project")
    parser.add_argument("--status", action="store_true", help="Show shipping status")
    args = parser.parse_args()

    tracker = load_tracker()

    if args.add:
        tracker = add_entry(tracker)
        generate_markdown(tracker)
    elif args.status:
        show_status(tracker)
    else:
        show_status(tracker)
        print("\n  Use --add to log a new project, --status for status only.")


if __name__ == "__main__":
    main()
