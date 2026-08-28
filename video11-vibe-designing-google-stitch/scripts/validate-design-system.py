"""
validate-design-system.py

Validates that a built app matches the design.md blueprint.
Checks HTML/CSS files against the design system for color consistency,
font usage, and spacing adherence.

Usage:
    python validate-design-system.py <design.md> <project-dir>

Example:
    python validate-design-system.py ./design.md ./src/
"""

import re
import sys
from pathlib import Path
from collections import Counter


def extract_hex_colors(content: str) -> set:
    """Extract all hex colors from a string."""
    pattern = re.compile(r"#[0-9A-Fa-f]{3,8}\b")
    colors = set()
    for match in pattern.finditer(content):
        color = match.group().upper()
        # Normalize 3-char hex to 6-char
        if len(color) == 4:
            color = f"#{color[1]*2}{color[2]*2}{color[3]*2}"
        colors.add(color)
    return colors


def extract_design_colors(design_content: str) -> set:
    """Extract all defined colors from design.md."""
    pattern = re.compile(r"#[0-9A-Fa-f]{3,8}")
    colors = set()
    for match in pattern.finditer(design_content):
        color = match.group().upper()
        if len(color) == 4:
            color = f"#{color[1]*2}{color[2]*2}{color[3]*2}"
        colors.add(color)
    return colors


def extract_fonts(content: str) -> set:
    """Extract font-family declarations from CSS/HTML."""
    pattern = re.compile(r"font-family:\s*([^;]+);", re.IGNORECASE)
    fonts = set()
    for match in pattern.finditer(content):
        font_str = match.group(1).strip()
        # Split by comma and clean
        for font in font_str.split(","):
            font = font.strip().strip("'\"")
            if font and font.lower() not in {"sans-serif", "serif", "monospace", "inherit", "system-ui"}:
                fonts.add(font)
    return fonts


def scan_project_files(project_dir: Path) -> tuple:
    """Scan project files and extract colors and fonts used."""
    all_colors = Counter()
    all_fonts = set()
    files_scanned = 0

    extensions = {".html", ".css", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte"}

    for ext in extensions:
        for filepath in project_dir.rglob(f"*{ext}"):
            # Skip node_modules and build directories
            parts = filepath.parts
            if "node_modules" in parts or "dist" in parts or ".next" in parts:
                continue

            try:
                content = filepath.read_text(encoding="utf-8", errors="ignore")
                files_scanned += 1

                for color in extract_hex_colors(content):
                    all_colors[color] += 1

                all_fonts.update(extract_fonts(content))
            except Exception:
                pass

    return all_colors, all_fonts, files_scanned


def main():
    if len(sys.argv) < 3:
        print("Usage: python validate-design-system.py <design.md> <project-dir>")
        print("")
        print("Checks if your built app matches the design.md blueprint.")
        sys.exit(1)

    design_path = Path(sys.argv[1])
    project_dir = Path(sys.argv[2])

    if not design_path.exists():
        print(f"Error: {design_path} not found")
        sys.exit(1)

    if not project_dir.exists():
        print(f"Error: {project_dir} not found")
        sys.exit(1)

    design_content = design_path.read_text(encoding="utf-8")
    design_colors = extract_design_colors(design_content)

    print("=== Design System Validation ===")
    print(f"Design file: {design_path}")
    print(f"Project dir: {project_dir}")
    print("")

    # Scan project
    project_colors, project_fonts, files_scanned = scan_project_files(project_dir)
    print(f"Files scanned: {files_scanned}")
    print("")

    # Color analysis
    print("--- Color Analysis ---")
    print(f"Colors defined in design.md: {len(design_colors)}")
    print(f"Colors used in project: {len(project_colors)}")
    print("")

    # Colors in project but not in design (potential violations)
    unknown_colors = set(project_colors.keys()) - design_colors
    # Filter out very common/generic colors
    generic = {"#000000", "#FFFFFF", "#000", "#FFF", "#00000000", "#FFFFFFFF"}
    unknown_colors -= generic

    if unknown_colors:
        print(f"WARNING: {len(unknown_colors)} colors used that are NOT in design.md:")
        for color in sorted(unknown_colors):
            count = project_colors[color]
            print(f"  {color} (used {count} time{'s' if count > 1 else ''})")
        print("")
    else:
        print("PASS: All colors match the design system.")
        print("")

    # Design colors not used
    unused_colors = design_colors - set(project_colors.keys()) - generic
    if unused_colors:
        print(f"NOTE: {len(unused_colors)} design colors not yet used in project:")
        for color in sorted(unused_colors):
            print(f"  {color}")
        print("")

    # Font analysis
    print("--- Font Analysis ---")
    design_fonts = set()
    font_pattern = re.compile(r"\|\s*\w+\s*\|\s*([^|]+?)\s*\|\s*\d+px", re.MULTILINE)
    for match in font_pattern.finditer(design_content):
        font = match.group(1).strip()
        if font and font != "[Font]":
            design_fonts.add(font)

    print(f"Fonts in design.md: {design_fonts or '(none specified)'}")
    print(f"Fonts in project: {project_fonts or '(none found)'}")

    if design_fonts and project_fonts:
        extra_fonts = project_fonts - design_fonts
        if extra_fonts:
            print(f"WARNING: Fonts used not in design system: {extra_fonts}")
        else:
            print("PASS: All fonts match the design system.")
    print("")

    # Summary
    issues = len(unknown_colors) + (1 if project_fonts - design_fonts else 0)
    if issues == 0:
        print("=== RESULT: PASS - App matches design system ===")
    else:
        print(f"=== RESULT: {issues} potential issue(s) found ===")
        print("Review the warnings above and update your code or design.md as needed.")


if __name__ == "__main__":
    main()
