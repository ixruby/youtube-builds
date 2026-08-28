"""
Premium Website Builder Script

Automates the Level 3 workflow from the video:
1. Assembles component prompts into a single build instruction
2. Adds the normalization prompt
3. Generates a ready-to-use Claude Code prompt file

Usage:
    python build-site.py <project-name> [--prompts-dir ./prompts]
"""

import sys
import os
from pathlib import Path
from datetime import datetime


def load_prompts(prompts_dir: Path) -> list:
    """Load all prompt files in order."""
    prompts = []
    for prompt_file in sorted(prompts_dir.glob("*.md")):
        content = prompt_file.read_text(encoding="utf-8")
        prompts.append({
            "file": prompt_file.name,
            "content": content
        })
    return prompts


def generate_build_prompt(project_name: str, prompts: list) -> str:
    """
    Combine all prompts into a single Claude Code build instruction.
    This implements the Level 3 workflow:
    1. Assemble components (prompts 01-05)
    2. Normalize design (prompt 06)
    """
    sections = []

    # Header
    sections.append(f"""# Build Prompt for: {project_name}
# Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}
# Workflow: Level 3 (Component Assembly + Normalization + Motion)

---

## Project Setup

Create a new website project called "{project_name}" with the following structure:
- index.html (single page)
- styles.css (all styling, using CSS custom properties for design tokens)
- scripts.js (scroll animations, intersection observer, performance optimizations)
- assets/ (for images, videos, fonts)

Use Inter from Google Fonts. Dark theme. Mobile-responsive. Premium feel.

---
""")

    # Component prompts (01-05)
    for prompt in prompts:
        if prompt["file"] != "06-normalize.md":
            sections.append(f"\n{prompt['content']}\n\n---\n")

    # Normalization prompt last
    normalize = next((p for p in prompts if p["file"] == "06-normalize.md"), None)
    if normalize:
        sections.append(f"""
## CRITICAL: Apply After All Sections Are Built

{normalize['content']}

---
""")

    # Content and animation instructions
    sections.append("""
## Final Steps

### Content
Replace ALL placeholder text with content specific to the product. Every headline, every description, every testimonial should feel real and specific. Generic copy kills premium feel.

### Animation
- Add a video background to the hero section (provide MP4 path or use CSS gradient fallback)
- Implement scroll-reveal animations using Intersection Observer
- Add staggered entrance animations for card grids
- Respect prefers-reduced-motion

### Performance
- Lazy load all images below the fold
- Preload critical assets (hero video/image, fonts)
- Use requestAnimationFrame for all scroll-tied animations
- Ensure 60fps animation performance
""")

    return "\n".join(sections)


def main():
    project_name = sys.argv[1] if len(sys.argv) > 1 else "my-premium-site"

    # Find prompts directory
    script_dir = Path(__file__).parent
    prompts_dir = script_dir.parent / "prompts"

    if not prompts_dir.exists():
        print(f"[ERROR] Prompts directory not found: {prompts_dir}")
        sys.exit(1)

    prompts = load_prompts(prompts_dir)
    print(f"[OK] Loaded {len(prompts)} prompt files from {prompts_dir}")

    # Generate combined build prompt
    build_prompt = generate_build_prompt(project_name, prompts)

    # Save to output file
    output_dir = script_dir.parent / "output"
    output_dir.mkdir(exist_ok=True)
    output_file = output_dir / f"build-prompt-{project_name}.md"
    output_file.write_text(build_prompt, encoding="utf-8")

    print(f"[OK] Generated build prompt: {output_file}")
    print(f"\n     Open Claude Code and paste the contents of this file.")
    print(f"     Or use: cat {output_file.name} | claude")
    print(f"\n     File size: {len(build_prompt)} characters")
    print(f"     Sections: {len(prompts)} components + normalization")


if __name__ == "__main__":
    main()
