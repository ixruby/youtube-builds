"""
Market Intelligence Tool (Worksheet 1)
Scrapes job postings, analyzes requirements, and identifies skill patterns.

Usage:
    python market_intelligence.py --companies "Google,Meta,OpenAI,Anthropic,Microsoft"
    python market_intelligence.py --file companies.txt
    python market_intelligence.py --interactive
"""

import json
import os
import sys
import argparse
from datetime import datetime
from pathlib import Path
from collections import Counter

# Output directory
OUTPUT_DIR = Path(__file__).parent.parent / "worksheets" / "01-market-intelligence"


def ensure_output_dir():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def get_companies_interactive() -> list[str]:
    """Prompt user to enter target companies."""
    print("\n=== MARKET INTELLIGENCE: Step 1 ===")
    print("List 10-20 companies you want to target.")
    print("Enter one company per line. Type 'done' when finished.\n")

    companies = []
    while True:
        company = input(f"  Company #{len(companies) + 1}: ").strip()
        if company.lower() == "done":
            break
        if company:
            companies.append(company)

    if len(companies) < 10:
        print(f"\n  Warning: You listed {len(companies)} companies. The recommendation is 10-20.")
        proceed = input("  Continue anyway? (y/n): ").strip().lower()
        if proceed != "y":
            print("  Add more companies and try again.")
            sys.exit(0)

    return companies


def collect_job_roles() -> list[str]:
    """Collect target job roles."""
    default_roles = [
        "AI Engineer",
        "ML Engineer",
        "MLOps Engineer",
        "Staff AI Engineer",
        "Data Scientist",
        "Applied Scientist",
    ]

    print("\n=== TARGET ROLES ===")
    print("Default roles:")
    for i, role in enumerate(default_roles, 1):
        print(f"  {i}. {role}")

    use_defaults = input("\nUse defaults? (y/n): ").strip().lower()
    if use_defaults == "y":
        return default_roles

    print("Enter roles (one per line, 'done' to finish):")
    roles = []
    while True:
        role = input(f"  Role #{len(roles) + 1}: ").strip()
        if role.lower() == "done":
            break
        if role:
            roles.append(role)

    return roles or default_roles


def collect_job_descriptions() -> list[dict]:
    """Guide user through collecting job descriptions."""
    print("\n=== JOB DESCRIPTION COLLECTION ===")
    print("Now paste job descriptions from your target companies.")
    print("Sources: LinkedIn, Naukri, Y Combinator, company career pages")
    print("Paste each job description, then type 'END' on a new line.")
    print("Type 'done' to finish collecting.\n")

    descriptions = []
    while True:
        company = input(f"Company name (or 'done'): ").strip()
        if company.lower() == "done":
            break

        role = input(f"Role title: ").strip()
        print(f"Paste job description (type 'END' on a new line to finish):")

        lines = []
        while True:
            line = input()
            if line.strip() == "END":
                break
            lines.append(line)

        description = "\n".join(lines)
        descriptions.append({
            "company": company,
            "role": role,
            "description": description,
            "collected_at": datetime.now().isoformat(),
        })
        print(f"  Saved! ({len(descriptions)} descriptions collected)\n")

    return descriptions


def analyze_descriptions(descriptions: list[dict]) -> dict:
    """Analyze job descriptions to find patterns."""
    # Common AI/ML skills to look for
    skill_keywords = {
        "python": ["python"],
        "pytorch": ["pytorch", "torch"],
        "tensorflow": ["tensorflow", "tf2", "keras"],
        "transformers": ["transformer", "attention mechanism", "bert", "gpt"],
        "llm": ["llm", "large language model", "foundation model"],
        "rag": ["rag", "retrieval augmented", "retrieval-augmented"],
        "fine_tuning": ["fine-tuning", "fine tuning", "finetuning", "lora", "qlora", "peft"],
        "mlops": ["mlops", "ml ops", "model deployment", "model serving"],
        "data_pipelines": ["data pipeline", "etl", "data engineering", "airflow", "dagster"],
        "cloud_aws": ["aws", "sagemaker", "bedrock"],
        "cloud_gcp": ["gcp", "google cloud", "vertex ai"],
        "cloud_azure": ["azure", "azure ml"],
        "docker_k8s": ["docker", "kubernetes", "k8s", "containeriz"],
        "sql": ["sql", "postgresql", "mysql"],
        "vector_db": ["vector database", "pinecone", "weaviate", "chromadb", "qdrant", "vector store"],
        "langchain": ["langchain", "llamaindex", "llama index"],
        "agents": ["agent", "agentic", "multi-agent", "tool use"],
        "evaluation": ["evaluation", "evals", "benchmarking", "a/b test"],
        "monitoring": ["monitoring", "observability", "logging", "alerting"],
        "distributed": ["distributed", "spark", "ray", "dask"],
        "ci_cd": ["ci/cd", "github actions", "jenkins", "continuous"],
        "ml_system_design": ["system design", "architecture", "scalab"],
        "computer_vision": ["computer vision", "image", "object detection", "segmentation"],
        "nlp": ["nlp", "natural language", "text processing", "tokeniz"],
        "reinforcement_learning": ["reinforcement learning", "rl", "reward model", "rlhf"],
        "statistics": ["statistics", "statistical", "hypothesis test", "bayesian"],
        "communication": ["communication", "cross-functional", "stakeholder", "present"],
    }

    skill_counts = Counter()
    company_skills = {}

    for desc in descriptions:
        text = desc["description"].lower()
        company = desc["company"]
        found_skills = set()

        for skill, keywords in skill_keywords.items():
            for kw in keywords:
                if kw in text:
                    skill_counts[skill] += 1
                    found_skills.add(skill)
                    break

        company_skills[f"{company} - {desc['role']}"] = sorted(found_skills)

    # Sort by frequency
    ranked_skills = skill_counts.most_common()

    return {
        "total_descriptions": len(descriptions),
        "ranked_skills": ranked_skills,
        "company_breakdown": company_skills,
        "top_3_skills": [s[0] for s in ranked_skills[:3]],
        "top_3_project_types": identify_project_types(descriptions),
    }


def identify_project_types(descriptions: list[dict]) -> list[str]:
    """Identify the most common project types from descriptions."""
    project_keywords = {
        "LLM/GenAI Application": ["llm", "genai", "generative", "chatbot", "conversational"],
        "ML Pipeline/Platform": ["pipeline", "platform", "mlops", "infrastructure"],
        "Recommendation System": ["recommend", "personalization", "ranking"],
        "Search/Retrieval (RAG)": ["search", "retrieval", "rag", "information retrieval"],
        "Computer Vision System": ["computer vision", "image", "video", "visual"],
        "NLP System": ["nlp", "text", "language understanding", "classification"],
        "Agentic AI System": ["agent", "agentic", "autonomous", "multi-agent"],
        "Data Analytics/Insights": ["analytics", "insights", "dashboar", "reporting"],
        "Fraud/Anomaly Detection": ["fraud", "anomaly", "detection", "security"],
        "Autonomous Systems": ["autonomous", "robotics", "self-driving", "drone"],
    }

    type_counts = Counter()
    for desc in descriptions:
        text = desc["description"].lower()
        for ptype, keywords in project_keywords.items():
            for kw in keywords:
                if kw in text:
                    type_counts[ptype] += 1
                    break

    return [t[0] for t in type_counts.most_common(3)]


def self_assessment(analysis: dict) -> dict:
    """Guide user through honest self-assessment."""
    print("\n=== HONEST MIRROR: Self-Assessment ===")
    print("Rate yourself on each in-demand skill (1=Beginner, 2=Intermediate, 3=Advanced, 4=Expert)\n")

    assessment = {}
    for skill, count in analysis["ranked_skills"]:
        while True:
            try:
                level = int(input(f"  {skill} (mentioned {count}x): ").strip())
                if 1 <= level <= 4:
                    assessment[skill] = {
                        "level": level,
                        "level_name": ["", "Beginner", "Intermediate", "Advanced", "Expert"][level],
                        "market_demand": count,
                    }
                    break
                print("    Enter 1-4")
            except ValueError:
                print("    Enter a number 1-4")

    return assessment


def generate_report(companies: list[str], roles: list[str], analysis: dict, assessment: dict):
    """Generate the market intelligence report."""
    ensure_output_dir()

    report = {
        "generated_at": datetime.now().isoformat(),
        "target_companies": companies,
        "target_roles": roles,
        "analysis": {
            "total_descriptions_analyzed": analysis["total_descriptions"],
            "ranked_skills": [
                {"skill": s, "mentions": c} for s, c in analysis["ranked_skills"]
            ],
            "top_3_skills": analysis["top_3_skills"],
            "top_3_project_types": analysis["top_3_project_types"],
            "company_breakdown": analysis["company_breakdown"],
        },
        "self_assessment": assessment,
        "priority_gaps": [
            skill for skill, data in assessment.items()
            if data["level"] <= 2 and data["market_demand"] >= 2
        ],
    }

    # Save JSON
    json_path = OUTPUT_DIR / "market_intelligence_report.json"
    with open(json_path, "w") as f:
        json.dump(report, f, indent=2)

    # Save readable report
    md_path = OUTPUT_DIR / "market_intelligence_report.md"
    with open(md_path, "w") as f:
        f.write("# Market Intelligence Report\n\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")

        f.write("## Target Companies\n\n")
        for c in companies:
            f.write(f"- {c}\n")

        f.write("\n## Skill Demand Ranking\n\n")
        f.write("| Rank | Skill | Mentions | Your Level | Gap? |\n")
        f.write("|------|-------|----------|------------|------|\n")
        for i, (skill, count) in enumerate(analysis["ranked_skills"], 1):
            level = assessment.get(skill, {}).get("level_name", "N/A")
            gap = "YES" if assessment.get(skill, {}).get("level", 0) <= 2 else "No"
            f.write(f"| {i} | {skill} | {count} | {level} | {gap} |\n")

        f.write("\n## Top 3 In-Demand Project Types\n\n")
        for i, pt in enumerate(analysis["top_3_project_types"], 1):
            f.write(f"{i}. {pt}\n")

        f.write("\n## Priority Gaps (High Demand + Low Skill)\n\n")
        for gap in report["priority_gaps"]:
            f.write(f"- **{gap}** (demand: {assessment[gap]['market_demand']}x, level: {assessment[gap]['level_name']})\n")

        f.write("\n## Next Step\n\n")
        f.write("Take these priority gaps into Worksheet 2 (Gap Analysis) to build your learning plan.\n")

    print(f"\n=== REPORT SAVED ===")
    print(f"  JSON: {json_path}")
    print(f"  Markdown: {md_path}")
    print(f"\n  Priority gaps identified: {len(report['priority_gaps'])}")
    print(f"  Next: Run gap_analysis.py with these results")

    return report


def main():
    parser = argparse.ArgumentParser(description="Market Intelligence Tool (Worksheet 1)")
    parser.add_argument("--companies", type=str, help="Comma-separated list of target companies")
    parser.add_argument("--file", type=str, help="File with one company per line")
    parser.add_argument("--interactive", action="store_true", help="Interactive mode (recommended)")
    parser.add_argument("--demo", action="store_true", help="Run with demo data to see output format")
    args = parser.parse_args()

    if args.demo:
        print("Running in demo mode...")
        companies = ["Google", "Meta", "OpenAI", "Anthropic", "Microsoft", "Amazon", "Apple", "Netflix", "Stripe", "Databricks"]
        roles = ["AI Engineer", "ML Engineer", "MLOps Engineer"]
        # Demo analysis
        analysis = {
            "total_descriptions": 10,
            "ranked_skills": [
                ("python", 10), ("pytorch", 8), ("llm", 7), ("transformers", 7),
                ("mlops", 6), ("docker_k8s", 6), ("agents", 5), ("cloud_aws", 5),
                ("sql", 5), ("data_pipelines", 4), ("evaluation", 4), ("rag", 4),
                ("monitoring", 3), ("ml_system_design", 3), ("communication", 3),
            ],
            "top_3_skills": ["python", "pytorch", "llm"],
            "top_3_project_types": ["LLM/GenAI Application", "ML Pipeline/Platform", "Agentic AI System"],
            "company_breakdown": {},
        }
        assessment = {s: {"level": (i % 4) + 1, "level_name": ["", "Beginner", "Intermediate", "Advanced", "Expert"][(i % 4) + 1], "market_demand": c} for i, (s, c) in enumerate(analysis["ranked_skills"])}
        generate_report(companies, roles, analysis, assessment)
        return

    if args.companies:
        companies = [c.strip() for c in args.companies.split(",")]
    elif args.file:
        with open(args.file) as f:
            companies = [line.strip() for line in f if line.strip()]
    else:
        companies = get_companies_interactive()

    roles = collect_job_roles()

    print(f"\n  Targeting {len(companies)} companies across {len(roles)} roles.")
    print(f"  Now collect job descriptions from these companies.\n")

    descriptions = collect_job_descriptions()

    if not descriptions:
        print("No job descriptions collected. Exiting.")
        sys.exit(1)

    analysis = analyze_descriptions(descriptions)
    assessment = self_assessment(analysis)
    generate_report(companies, roles, analysis, assessment)


if __name__ == "__main__":
    main()
