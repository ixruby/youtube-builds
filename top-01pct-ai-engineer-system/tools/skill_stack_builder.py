"""
Skill Stack Builder (Worksheet 4)
Audit and build your unique combination of technical + non-technical skills.

Usage:
    python skill_stack_builder.py
"""

import json
from datetime import datetime
from pathlib import Path

OUTPUT_DIR = Path(__file__).parent.parent / "worksheets" / "04-skill-stack"


def ensure_output_dir():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


SKILL_DIMENSIONS = {
    "technical_depth": {
        "name": "Technical Depth",
        "description": "Core ML/AI knowledge — algorithms, math, architecture",
        "examples": ["Can implement gradient descent from scratch", "Understand transformer internals", "Know when algorithms fail"],
    },
    "system_design": {
        "name": "System Design",
        "description": "End-to-end architecture — pipelines, deployment, monitoring",
        "examples": ["Design a production ML pipeline", "Handle scale and reliability", "MLOps practices"],
    },
    "communication": {
        "name": "Communication",
        "description": "Explaining complex things simply, presenting, writing",
        "examples": ["Explain ML concepts to non-technical stakeholders", "Write clear documentation", "Present technical decisions"],
    },
    "business_understanding": {
        "name": "Business Understanding",
        "description": "How AI drives revenue, ROI thinking, product sense",
        "examples": ["Frame AI projects in terms of business impact", "Prioritize by revenue potential", "Understand unit economics"],
    },
    "persuasion": {
        "name": "Persuasion",
        "description": "Selling ideas, getting buy-in, influencing decisions",
        "examples": ["Convince leadership to invest in AI", "Get team buy-in on technical direction", "Negotiate project scope"],
    },
    "domain_expertise": {
        "name": "Domain Expertise",
        "description": "Deep knowledge in a specific industry or problem space",
        "examples": ["Healthcare ML", "Financial modeling", "NLP for legal", "Computer vision for manufacturing"],
    },
}


def audit_current_skills() -> dict:
    """Rate current skills across all dimensions."""
    print("\n=== SKILL STACK AUDIT ===")
    print("Rate yourself 1-10 on each dimension.\n")

    ratings = {}
    for key, dim in SKILL_DIMENSIONS.items():
        print(f"\n  {dim['name']}: {dim['description']}")
        print(f"  Examples: {', '.join(dim['examples'])}")
        while True:
            try:
                rating = int(input(f"  Your rating (1-10): ").strip())
                if 1 <= rating <= 10:
                    ratings[key] = rating
                    break
            except ValueError:
                pass
            print("    Enter 1-10")

    return ratings


def identify_unique_combination(ratings: dict) -> dict:
    """Identify strengths and the unique combination."""
    sorted_skills = sorted(ratings.items(), key=lambda x: x[1], reverse=True)
    strengths = [s for s, r in sorted_skills if r >= 7]
    weaknesses = [s for s, r in sorted_skills if r <= 4]

    print("\n=== YOUR SKILL PROFILE ===")
    print("\n  Strengths (7+):")
    for s in strengths:
        print(f"    + {SKILL_DIMENSIONS[s]['name']}: {ratings[s]}/10")

    print("\n  Weaknesses (4 or below):")
    for w in weaknesses:
        print(f"    - {SKILL_DIMENSIONS[w]['name']}: {ratings[w]}/10")

    print("\n  Your unique combination is the intersection of your top skills.")
    print("  The rarer the combination, the more irreplaceable you are.\n")

    # Ask for domain specialization
    domain = input("  What specific domain/industry do you specialize in (or want to)? ").strip()
    superpower = input("  What's the ONE thing you do better than most? ").strip()

    return {
        "strengths": strengths,
        "weaknesses": weaknesses,
        "domain": domain,
        "superpower": superpower,
    }


def create_development_plan(ratings: dict, profile: dict) -> list[dict]:
    """Create a plan to strengthen the weakest non-technical skill."""
    print("\n=== SKILL DEVELOPMENT PLAN ===")

    # Find weakest non-technical skill
    non_technical = ["communication", "business_understanding", "persuasion"]
    weakest_nt = min(non_technical, key=lambda s: ratings.get(s, 5))

    print(f"\n  Your weakest non-technical skill: {SKILL_DIMENSIONS[weakest_nt]['name']} ({ratings[weakest_nt]}/10)")
    print(f"  This is often the biggest differentiator for top 0.1% engineers.\n")

    actions = []
    if weakest_nt == "communication":
        actions = [
            "Practice explaining your current project to a non-technical friend weekly",
            "Write one technical blog post per month in plain language",
            "Record a 5-minute video explaining a concept you learned this week",
            "Join a local meetup and present a lightning talk",
        ]
    elif weakest_nt == "business_understanding":
        actions = [
            "For every project, write a 1-paragraph business case first",
            "Read one case study per week about AI driving business results",
            "Calculate the ROI of your current/recent ML projects",
            "Shadow a product manager or business stakeholder for a day",
        ]
    elif weakest_nt == "persuasion":
        actions = [
            "Practice framing technical decisions as business opportunities",
            "Write a 1-page proposal for an AI project and pitch it to someone",
            "Study how successful AI leaders communicate (blog posts, talks)",
            "In every meeting, practice summarizing your point in under 30 seconds",
        ]

    print("  Recommended actions:")
    for i, a in enumerate(actions, 1):
        print(f"    {i}. {a}")

    return [{"skill": weakest_nt, "actions": actions}]


def generate_report(ratings: dict, profile: dict, plan: list[dict]):
    """Generate the skill stack report."""
    ensure_output_dir()

    report = {
        "generated_at": datetime.now().isoformat(),
        "ratings": ratings,
        "profile": profile,
        "development_plan": plan,
    }

    json_path = OUTPUT_DIR / "skill_stack_report.json"
    with open(json_path, "w") as f:
        json.dump(report, f, indent=2)

    md_path = OUTPUT_DIR / "skill_stack_report.md"
    with open(md_path, "w") as f:
        f.write("# Skill Stack Profile\n\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")

        f.write("## Skill Ratings\n\n")
        f.write("| Dimension | Rating | Status |\n")
        f.write("|-----------|--------|--------|\n")
        for key, dim in SKILL_DIMENSIONS.items():
            r = ratings[key]
            status = "Strong" if r >= 7 else "Developing" if r >= 5 else "Gap"
            bar = "#" * r + "." * (10 - r)
            f.write(f"| {dim['name']} | {bar} {r}/10 | {status} |\n")

        f.write(f"\n## Unique Profile\n\n")
        f.write(f"- **Domain**: {profile['domain']}\n")
        f.write(f"- **Superpower**: {profile['superpower']}\n")
        f.write(f"- **Strengths**: {', '.join(SKILL_DIMENSIONS[s]['name'] for s in profile['strengths'])}\n")
        if profile['weaknesses']:
            f.write(f"- **Growth areas**: {', '.join(SKILL_DIMENSIONS[w]['name'] for w in profile['weaknesses'])}\n")

        f.write(f"\n## Development Plan\n\n")
        for p in plan:
            f.write(f"### Improve: {SKILL_DIMENSIONS[p['skill']]['name']}\n\n")
            for a in p["actions"]:
                f.write(f"- [ ] {a}\n")

        f.write("\n## The Irreplaceability Formula\n\n")
        f.write("Your unique value = Technical Depth + System Design + Communication + Business + Domain\n")
        f.write("The more dimensions you're strong in, the fewer people can replace you.\n")
        f.write("Focus on building a combination that's rare, not just deep in one area.\n")

    print(f"\n=== SKILL STACK REPORT SAVED ===")
    print(f"  JSON: {json_path}")
    print(f"  Markdown: {md_path}")


def main():
    ratings = audit_current_skills()
    profile = identify_unique_combination(ratings)
    plan = create_development_plan(ratings, profile)
    generate_report(ratings, profile, plan)


if __name__ == "__main__":
    main()
