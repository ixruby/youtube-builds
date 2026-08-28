"""
Gap Analysis Tool (Worksheet 2)
Identifies knowledge gaps, root causes, and creates a prioritized learning plan.

Usage:
    python gap_analysis.py                         # Interactive mode
    python gap_analysis.py --from-market-report     # Load from Worksheet 1 output
"""

import json
import sys
import argparse
from datetime import datetime
from pathlib import Path

OUTPUT_DIR = Path(__file__).parent.parent / "worksheets" / "02-gap-analysis"
MARKET_DIR = Path(__file__).parent.parent / "worksheets" / "01-market-intelligence"


def ensure_output_dir():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_market_report() -> dict | None:
    """Load market intelligence report if available."""
    report_path = MARKET_DIR / "market_intelligence_report.json"
    if report_path.exists():
        with open(report_path) as f:
            return json.load(f)
    return None


def get_skills_from_report(report: dict) -> list[str]:
    """Extract priority gaps from market report."""
    if report and "priority_gaps" in report:
        return report["priority_gaps"]
    if report and "analysis" in report:
        return [s["skill"] for s in report["analysis"]["ranked_skills"][:10]]
    return []


def deep_gap_analysis(skills: list[str]) -> list[dict]:
    """Run the 4-question gap analysis for each skill."""
    print("\n=== DEEP GAP ANALYSIS ===")
    print("For each skill, answer 4 questions honestly (y/n).\n")

    questions = [
        "Can you explain this to a friend WITHOUT looking it up?",
        "Can you build something with this FROM SCRATCH?",
        "Have you used this to solve a REAL problem (not a tutorial)?",
        "Would you survive INTERVIEW questions on this?",
    ]

    results = []
    for skill in skills:
        print(f"\n--- {skill.upper()} ---")
        answers = {}
        for q in questions:
            while True:
                a = input(f"  {q} (y/n): ").strip().lower()
                if a in ("y", "n"):
                    answers[q] = a == "y"
                    break
                print("    Please enter y or n")

        no_count = sum(1 for v in answers.values() if not v)

        root_cause = None
        if no_count > 0:
            print(f"\n  You have {no_count} gap(s) in {skill}. What's the root cause?")
            print("  1. Never learned it at all")
            print("  2. Learned superficially (tutorial-level only)")
            print("  3. Understood theory but never applied it")
            print("  4. Applied it but only in toy/notebook context")
            print("  5. Other")
            while True:
                try:
                    rc = int(input("  Root cause (1-5): ").strip())
                    if 1 <= rc <= 5:
                        root_causes = [
                            "", "Never learned", "Superficial/tutorial only",
                            "Theory without application", "Toy context only", "Other"
                        ]
                        root_cause = root_causes[rc]
                        break
                except ValueError:
                    pass
                print("    Enter 1-5")

        gap_severity = "critical" if no_count >= 3 else "moderate" if no_count >= 2 else "minor" if no_count == 1 else "none"

        results.append({
            "skill": skill,
            "answers": answers,
            "gaps_found": no_count,
            "severity": gap_severity,
            "root_cause": root_cause,
        })

    return results


def define_proof_of_mastery(gaps: list[dict]) -> list[dict]:
    """For each gap, define what proof of mastery looks like."""
    print("\n=== DEFINE PROOF OF MASTERY ===")
    print("For each gap, select what proof you'll create to show mastery.\n")

    proof_options = [
        "Explain it in a 5-minute video",
        "Explain it to a 5th grader",
        "Build a project around it from scratch",
        "Implement the algorithm/system from scratch",
        "Write a technical blog post about it",
        "Teach it to someone else and have them understand",
    ]

    for gap in gaps:
        if gap["severity"] == "none":
            gap["proof_plan"] = "Already mastered"
            continue

        print(f"\n--- {gap['skill'].upper()} (severity: {gap['severity']}) ---")
        print(f"  Root cause: {gap['root_cause']}")
        print(f"  What proof will show mastery?")
        for i, opt in enumerate(proof_options, 1):
            print(f"    {i}. {opt}")

        while True:
            try:
                choices = input("  Select proof types (comma-separated, e.g. 1,3): ").strip()
                indices = [int(x.strip()) for x in choices.split(",")]
                if all(1 <= i <= len(proof_options) for i in indices):
                    gap["proof_plan"] = [proof_options[i - 1] for i in indices]
                    break
            except ValueError:
                pass
            print(f"    Enter numbers 1-{len(proof_options)} separated by commas")

    return gaps


def generate_gap_report(gaps: list[dict]):
    """Generate the gap analysis report."""
    ensure_output_dir()

    report = {
        "generated_at": datetime.now().isoformat(),
        "total_skills_analyzed": len(gaps),
        "critical_gaps": [g for g in gaps if g["severity"] == "critical"],
        "moderate_gaps": [g for g in gaps if g["severity"] == "moderate"],
        "minor_gaps": [g for g in gaps if g["severity"] == "minor"],
        "mastered": [g for g in gaps if g["severity"] == "none"],
        "all_gaps": gaps,
    }

    # Save JSON
    json_path = OUTPUT_DIR / "gap_analysis_report.json"
    with open(json_path, "w") as f:
        json.dump(report, f, indent=2)

    # Save Markdown
    md_path = OUTPUT_DIR / "gap_analysis_report.md"
    with open(md_path, "w") as f:
        f.write("# Gap Analysis Report\n\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")

        f.write("## Summary\n\n")
        f.write(f"- Skills analyzed: {len(gaps)}\n")
        f.write(f"- Critical gaps: {len(report['critical_gaps'])}\n")
        f.write(f"- Moderate gaps: {len(report['moderate_gaps'])}\n")
        f.write(f"- Minor gaps: {len(report['minor_gaps'])}\n")
        f.write(f"- Already mastered: {len(report['mastered'])}\n\n")

        for severity in ["critical", "moderate", "minor"]:
            section_gaps = [g for g in gaps if g["severity"] == severity]
            if section_gaps:
                f.write(f"## {severity.upper()} Gaps\n\n")
                for g in section_gaps:
                    f.write(f"### {g['skill']}\n")
                    f.write(f"- **Root cause**: {g['root_cause']}\n")
                    f.write(f"- **Failed questions**: {g['gaps_found']}/4\n")
                    if isinstance(g.get("proof_plan"), list):
                        f.write(f"- **Proof of mastery**:\n")
                        for p in g["proof_plan"]:
                            f.write(f"  - [ ] {p}\n")
                    f.write("\n")

        f.write("## Next Step\n\n")
        f.write("Take these gaps into the 90-Day Proof Plan (Worksheet 3) to schedule your learning.\n")

    print(f"\n=== GAP ANALYSIS COMPLETE ===")
    print(f"  JSON: {json_path}")
    print(f"  Markdown: {md_path}")
    print(f"  Critical gaps: {len(report['critical_gaps'])}")
    print(f"  Next: Run ninety_day_plan.py to schedule your learning")


def main():
    parser = argparse.ArgumentParser(description="Gap Analysis Tool (Worksheet 2)")
    parser.add_argument("--from-market-report", action="store_true", help="Load skills from market intelligence report")
    args = parser.parse_args()

    skills = []
    if args.from_market_report:
        report = load_market_report()
        if report:
            skills = get_skills_from_report(report)
            print(f"Loaded {len(skills)} priority skills from market report.")
        else:
            print("No market report found. Run market_intelligence.py first.")
            print("Falling back to manual input.\n")

    if not skills:
        print("\n=== SKILL INPUT ===")
        print("Enter skills to analyze (one per line, 'done' to finish):")
        while True:
            skill = input(f"  Skill #{len(skills) + 1}: ").strip()
            if skill.lower() == "done":
                break
            if skill:
                skills.append(skill)

    if not skills:
        print("No skills to analyze. Exiting.")
        sys.exit(1)

    gaps = deep_gap_analysis(skills)
    gaps = define_proof_of_mastery(gaps)
    generate_gap_report(gaps)


if __name__ == "__main__":
    main()
