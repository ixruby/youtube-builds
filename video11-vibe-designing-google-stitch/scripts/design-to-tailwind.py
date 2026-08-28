"""
design-to-tailwind.py

Converts a Stitch design.md file into a Tailwind CSS configuration.
Parses colors, typography, spacing, and border-radius from the markdown
and generates a tailwind.config.js file.

Usage:
    python design-to-tailwind.py <design.md> [output-dir]

Example:
    python design-to-tailwind.py ./design.md ./my-project
"""

import re
import sys
import json
from pathlib import Path


def parse_colors(content: str) -> dict:
    """Extract color definitions from markdown tables."""
    colors = {}
    # Match table rows with hex colors: | Name | #hex | Usage |
    color_pattern = re.compile(
        r"\|\s*(\w[\w\s]*?)\s*\|\s*(#[0-9A-Fa-f]{3,8})\s*\|", re.MULTILINE
    )
    for match in color_pattern.finditer(content):
        name = match.group(1).strip().lower().replace(" ", "-")
        hex_val = match.group(2).strip()
        colors[name] = hex_val
    return colors


def parse_typography(content: str) -> dict:
    """Extract font families and sizes from markdown tables."""
    fonts = set()
    sizes = {}
    # Match typography table rows: | Element | Font | Size | Weight | Line Height |
    typo_pattern = re.compile(
        r"\|\s*(\w+)\s*\|\s*([^|]+?)\s*\|\s*(\d+)px\s*\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|",
        re.MULTILINE,
    )
    for match in typo_pattern.finditer(content):
        element = match.group(1).strip().lower()
        font = match.group(2).strip()
        size = match.group(3).strip()
        weight = match.group(4).strip()
        line_height = match.group(5).strip()

        if font and font != "[Font]":
            fonts.add(font)

        sizes[element] = {
            "size": f"{size}px",
            "lineHeight": line_height,
            "fontWeight": weight,
        }

    return {"families": list(fonts), "sizes": sizes}


def parse_spacing(content: str) -> dict:
    """Extract spacing scale from markdown tables."""
    spacing = {}
    # Match spacing table rows: | Token | Value | Usage |
    spacing_pattern = re.compile(
        r"\|\s*(\w+)\s*\|\s*(\d+)px\s*\|", re.MULTILINE
    )
    for match in spacing_pattern.finditer(content):
        token = match.group(1).strip()
        value = match.group(2).strip()
        spacing[token] = f"{value}px"
    return spacing


def parse_border_radius(content: str) -> dict:
    """Extract border radius values from markdown tables."""
    radii = {}
    # Match radius rows, handling both px and special values
    radius_pattern = re.compile(
        r"\|\s*(\w+)\s*\|\s*(\d+px|9999px)\s*\|", re.MULTILINE
    )
    for match in radius_pattern.finditer(content):
        token = match.group(1).strip()
        value = match.group(2).strip()
        radii[token] = value
    return radii


def generate_tailwind_config(
    colors: dict, typography: dict, spacing: dict, radii: dict
) -> str:
    """Generate a tailwind.config.js file from parsed design tokens."""
    # Build the extend object
    extend = {}

    if colors:
        extend["colors"] = colors

    if typography["families"]:
        extend["fontFamily"] = {
            "sans": typography["families"] + ["sans-serif"],
        }

    if typography["sizes"]:
        font_size = {}
        for name, vals in typography["sizes"].items():
            font_size[name] = [vals["size"], {"lineHeight": vals["lineHeight"]}]
        extend["fontSize"] = font_size

    if spacing:
        extend["spacing"] = spacing

    if radii:
        extend["borderRadius"] = radii

    # Serialize with proper formatting
    extend_json = json.dumps(extend, indent=6)
    # Remove outer braces and reindent for embedding
    extend_lines = extend_json.strip()

    config = f"""/** @type {{import('tailwindcss').Config}} */
export default {{
  content: [
    "./index.html",
    "./src/**/*.{{js,ts,jsx,tsx}}",
  ],
  theme: {{
    extend: {extend_lines},
  }},
  plugins: [],
}};
"""
    return config


def generate_css_variables(colors: dict, spacing: dict) -> str:
    """Generate a CSS custom properties file from design tokens."""
    lines = [":root {"]

    if colors:
        lines.append("  /* Colors */")
        for name, value in colors.items():
            lines.append(f"  --color-{name}: {value};")
        lines.append("")

    if spacing:
        lines.append("  /* Spacing */")
        for name, value in spacing.items():
            lines.append(f"  --space-{name}: {value};")
        lines.append("")

    lines.append("}")
    return "\n".join(lines)


def main():
    if len(sys.argv) < 2:
        print("Usage: python design-to-tailwind.py <design.md> [output-dir]")
        print("")
        print("Converts a Stitch design.md blueprint into Tailwind CSS config.")
        sys.exit(1)

    design_path = Path(sys.argv[1])
    output_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(".")

    if not design_path.exists():
        print(f"Error: {design_path} not found")
        sys.exit(1)

    content = design_path.read_text(encoding="utf-8")

    print(f"Parsing design system from: {design_path}")
    print("")

    # Parse all sections
    colors = parse_colors(content)
    typography = parse_typography(content)
    spacing = parse_spacing(content)
    radii = parse_border_radius(content)

    print(f"  Colors found: {len(colors)}")
    print(f"  Font families: {len(typography['families'])}")
    print(f"  Font sizes: {len(typography['sizes'])}")
    print(f"  Spacing tokens: {len(spacing)}")
    print(f"  Border radii: {len(radii)}")
    print("")

    # Generate files
    output_dir.mkdir(parents=True, exist_ok=True)

    # Tailwind config
    tailwind_config = generate_tailwind_config(colors, typography, spacing, radii)
    tailwind_path = output_dir / "tailwind.config.js"
    tailwind_path.write_text(tailwind_config, encoding="utf-8")
    print(f"  Generated: {tailwind_path}")

    # CSS variables
    css_vars = generate_css_variables(colors, spacing)
    css_path = output_dir / "design-tokens.css"
    css_path.write_text(css_vars, encoding="utf-8")
    print(f"  Generated: {css_path}")

    # Token JSON (for other tools)
    tokens = {
        "colors": colors,
        "typography": typography,
        "spacing": spacing,
        "borderRadius": radii,
    }
    tokens_path = output_dir / "design-tokens.json"
    tokens_path.write_text(json.dumps(tokens, indent=2), encoding="utf-8")
    print(f"  Generated: {tokens_path}")

    print("")
    print("Done! Files generated:")
    print(f"  - {tailwind_path} (Tailwind CSS configuration)")
    print(f"  - {css_path} (CSS custom properties)")
    print(f"  - {tokens_path} (Raw design tokens JSON)")


if __name__ == "__main__":
    main()
