"""
Personal Operating System / Thinking Framework (Worksheet 6)
Document and evolve your mental models for approaching AI problems.

Usage:
    python thinking_framework.py                # View current framework
    python thinking_framework.py --init         # Initialize your framework
    python thinking_framework.py --update       # Update a section
    python thinking_framework.py --evaluate     # Evaluate a new tool/framework
"""

import json
import argparse
from datetime import datetime
from pathlib import Path

OUTPUT_DIR = Path(__file__).parent.parent / "worksheets" / "06-thinking-framework"
FRAMEWORK_FILE = OUTPUT_DIR / "personal_os.json"


def ensure_output_dir():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_framework() -> dict:
    if FRAMEWORK_FILE.exists():
        with open(FRAMEWORK_FILE) as f:
            return json.load(f)
    return None


def save_framework(framework: dict):
    ensure_output_dir()
    with open(FRAMEWORK_FILE, "w") as f:
        json.dump(framework, f, indent=2)


def initialize_framework() -> dict:
    """Walk user through creating their personal operating system."""
    print("\n=== BUILD YOUR PERSONAL OPERATING SYSTEM ===")
    print("This is YOUR thinking framework. Be honest and specific.\n")

    framework = {
        "created_at": datetime.now().isoformat(),
        "last_updated": datetime.now().isoformat(),
        "version": 1,
    }

    # Problem approach
    print("--- How You Approach New Problems ---")
    print("Describe your step-by-step process when facing a new AI/ML problem.")
    print("(Enter each step, 'done' when finished)\n")
    steps = []
    while True:
        step = input(f"  Step {len(steps) + 1}: ").strip()
        if step.lower() == "done":
            break
        if step:
            steps.append(step)
    framework["problem_approach"] = steps

    # Tool evaluation
    print("\n--- How You Evaluate New Tools/Frameworks ---")
    print("What questions do you ask before adopting a new tool?")
    print("(Enter each criterion, 'done' when finished)\n")
    criteria = []
    while True:
        c = input(f"  Criterion {len(criteria) + 1}: ").strip()
        if c.lower() == "done":
            break
        if c:
            criteria.append(c)

    if not criteria:
        criteria = [
            "Does it solve a problem I actually have?",
            "What's the learning curve vs. the payoff?",
            "Is it production-ready or just a demo toy?",
            "What does the community/ecosystem look like?",
            "Will this matter in 2 years?",
        ]
        print("  (Using default criteria)")

    framework["tool_evaluation_criteria"] = criteria

    # Build vs. skip
    print("\n--- How You Decide What to Build vs. Skip ---")
    print("What's your filter for deciding if something is worth building?")
    print("(Enter each filter, 'done' when finished)\n")
    filters = []
    while True:
        f = input(f"  Filter {len(filters) + 1}: ").strip()
        if f.lower() == "done":
            break
        if f:
            filters.append(f)
    framework["build_vs_skip_filters"] = filters

    # Debugging mental model
    print("\n--- How You Debug Failures ---")
    print("Describe your debugging process when something goes wrong.")
    print("(Enter each step, 'done' when finished)\n")
    debug_steps = []
    while True:
        d = input(f"  Step {len(debug_steps) + 1}: ").strip()
        if d.lower() == "done":
            break
        if d:
            debug_steps.append(d)
    framework["debugging_process"] = debug_steps

    # Learning mental model
    print("\n--- How You Learn New Concepts ---")
    print("Describe your ideal learning process (historical study method recommended).")
    print("(Enter each step, 'done' when finished)\n")
    learn_steps = []
    while True:
        l = input(f"  Step {len(learn_steps) + 1}: ").strip()
        if l.lower() == "done":
            break
        if l:
            learn_steps.append(l)

    if not learn_steps:
        learn_steps = [
            "Trace the concept back to its historical origin",
            "Read the progression of key papers/developments",
            "Identify the patterns researchers followed",
            "Implement the core idea from scratch",
            "Apply it to a real problem",
            "Teach it to someone else",
        ]
        print("  (Using recommended historical study method)")

    framework["learning_process"] = learn_steps

    # AI evolution understanding
    print("\n--- AI Evolution Timeline ---")
    print("Rate your understanding of each era (1-10):\n")
    eras = [
        ("statistics", "Classical Statistics"),
        ("classical_ml", "Classical Machine Learning"),
        ("deep_learning", "Deep Learning"),
        ("foundation_models", "Foundation Models (LLMs)"),
        ("agentic_ai", "Agentic AI"),
        ("autonomous_systems", "Autonomous Systems"),
    ]
    era_ratings = {}
    for key, name in eras:
        while True:
            try:
                r = int(input(f"  {name}: ").strip())
                if 1 <= r <= 10:
                    era_ratings[key] = r
                    break
            except ValueError:
                pass
            print("    Enter 1-10")
    framework["ai_evolution_understanding"] = era_ratings

    # Core beliefs
    print("\n--- Your Core Beliefs About AI Engineering ---")
    print("What are your strongly-held opinions about AI/ML?")
    print("(Enter each belief, 'done' when finished)\n")
    beliefs = []
    while True:
        b = input(f"  Belief {len(beliefs) + 1}: ").strip()
        if b.lower() == "done":
            break
        if b:
            beliefs.append(b)
    framework["core_beliefs"] = beliefs

    save_framework(framework)
    generate_markdown(framework)

    print(f"\n=== PERSONAL OS CREATED ===")
    print(f"  Review and update monthly. This is a living document.")

    return framework


def evaluate_tool(framework: dict):
    """Evaluate a new tool/framework using your criteria."""
    print("\n=== TOOL EVALUATION ===\n")

    tool_name = input("  Tool/framework name: ").strip()
    tool_url = input("  URL or description: ").strip()

    criteria = framework.get("tool_evaluation_criteria", [])
    if not criteria:
        print("  No evaluation criteria set. Run --init first.")
        return

    print(f"\n  Evaluating '{tool_name}' against your criteria:\n")

    scores = {}
    for c in criteria:
        while True:
            try:
                score = int(input(f"  {c} (1-10): ").strip())
                if 1 <= score <= 10:
                    scores[c] = score
                    break
            except ValueError:
                pass

    avg = sum(scores.values()) / len(scores) if scores else 0
    verdict = "ADOPT" if avg >= 7 else "CONSIDER" if avg >= 5 else "SKIP"

    print(f"\n  Average score: {avg:.1f}/10")
    print(f"  Verdict: {verdict}")

    # Log the evaluation
    if "evaluations" not in framework:
        framework["evaluations"] = []

    framework["evaluations"].append({
        "tool": tool_name,
        "url": tool_url,
        "scores": scores,
        "average": round(avg, 1),
        "verdict": verdict,
        "evaluated_at": datetime.now().isoformat(),
    })

    framework["last_updated"] = datetime.now().isoformat()
    save_framework(framework)
    generate_markdown(framework)


def generate_markdown(framework: dict):
    """Generate Markdown view of the personal OS."""
    ensure_output_dir()
    md_path = OUTPUT_DIR / "personal_operating_system.md"

    with open(md_path, "w") as f:
        f.write("# Personal Operating System\n\n")
        f.write(f"Created: {framework.get('created_at', 'N/A')}\n")
        f.write(f"Last updated: {framework.get('last_updated', 'N/A')}\n")
        f.write(f"Version: {framework.get('version', 1)}\n\n")

        f.write("## How I Approach New Problems\n\n")
        for i, step in enumerate(framework.get("problem_approach", []), 1):
            f.write(f"{i}. {step}\n")

        f.write("\n## How I Evaluate Tools/Frameworks\n\n")
        for c in framework.get("tool_evaluation_criteria", []):
            f.write(f"- {c}\n")

        f.write("\n## Build vs. Skip Filters\n\n")
        for filt in framework.get("build_vs_skip_filters", []):
            f.write(f"- {filt}\n")

        f.write("\n## Debugging Process\n\n")
        for i, step in enumerate(framework.get("debugging_process", []), 1):
            f.write(f"{i}. {step}\n")

        f.write("\n## Learning Process (Historical Study Method)\n\n")
        for i, step in enumerate(framework.get("learning_process", []), 1):
            f.write(f"{i}. {step}\n")

        f.write("\n## AI Evolution Understanding\n\n")
        eras = framework.get("ai_evolution_understanding", {})
        era_names = {
            "statistics": "Classical Statistics",
            "classical_ml": "Classical ML",
            "deep_learning": "Deep Learning",
            "foundation_models": "Foundation Models",
            "agentic_ai": "Agentic AI",
            "autonomous_systems": "Autonomous Systems",
        }
        for key, name in era_names.items():
            r = eras.get(key, 0)
            bar = "#" * r + "." * (10 - r)
            f.write(f"- {name}: {bar} ({r}/10)\n")

        f.write("\n## Core Beliefs\n\n")
        for b in framework.get("core_beliefs", []):
            f.write(f"- {b}\n")

        if framework.get("evaluations"):
            f.write("\n## Tool Evaluations Log\n\n")
            f.write("| Tool | Score | Verdict | Date |\n")
            f.write("|------|-------|---------|------|\n")
            for e in framework["evaluations"]:
                date = e.get("evaluated_at", "")[:10]
                f.write(f"| {e['tool']} | {e['average']}/10 | {e['verdict']} | {date} |\n")

    print(f"  Markdown saved: {md_path}")


def main():
    parser = argparse.ArgumentParser(description="Thinking Framework / Personal OS (Worksheet 6)")
    parser.add_argument("--init", action="store_true", help="Initialize your framework")
    parser.add_argument("--update", action="store_true", help="Update a section")
    parser.add_argument("--evaluate", action="store_true", help="Evaluate a new tool")
    args = parser.parse_args()

    framework = load_framework()

    if args.init or framework is None:
        framework = initialize_framework()
    elif args.evaluate:
        evaluate_tool(framework)
    elif args.update:
        print("  Update mode: Re-run --init to rebuild, or edit the JSON directly.")
        print(f"  File: {FRAMEWORK_FILE}")
    else:
        if framework:
            generate_markdown(framework)
            print("\n=== YOUR PERSONAL OPERATING SYSTEM ===")
            print(f"  Loaded from: {FRAMEWORK_FILE}")
            print(f"  Version: {framework.get('version', 1)}")
            print(f"  Use --evaluate to evaluate a new tool")
            print(f"  Use --init to rebuild from scratch")
        else:
            print("  No framework found. Run with --init to create one.")


if __name__ == "__main__":
    main()
