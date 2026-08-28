#!/usr/bin/env python3
"""
Site Teardown Script
====================
Extracts HTML, CSS, JS, images, and fonts from any website.
Produces a complete teardown package for Claude Code to analyze.

Usage:
    python teardown.py <url> [--output <dir>] [--no-js] [--no-css] [--no-images]

Example:
    python teardown.py https://openhands.ai --output designs/openhands/
"""

import argparse
import os
import re
import sys
from pathlib import Path
from urllib.parse import urljoin, urlparse

try:
    import requests
except ImportError:
    print("Installing requests...")
    os.system(f"{sys.executable} -m pip install requests")
    import requests

try:
    from bs4 import BeautifulSoup
except ImportError:
    print("Installing beautifulsoup4...")
    os.system(f"{sys.executable} -m pip install beautifulsoup4")
    from bs4 import BeautifulSoup


def fetch_url(url: str, timeout: int = 30) -> str | None:
    """Fetch URL content with error handling."""
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        resp = requests.get(url, headers=headers, timeout=timeout)
        resp.raise_for_status()
        return resp.text
    except Exception as e:
        print(f"  [WARN] Failed to fetch {url}: {e}")
        return None


def extract_css_links(soup: BeautifulSoup, base_url: str) -> list[str]:
    """Extract all CSS file URLs from the page."""
    css_urls = []
    for link in soup.find_all("link", rel="stylesheet"):
        href = link.get("href")
        if href:
            css_urls.append(urljoin(base_url, href))
    # Also check for <style> tags with @import
    for style in soup.find_all("style"):
        if style.string:
            imports = re.findall(r'@import\s+url\(["\']?([^"\')+)["\']?\)', style.string)
            for imp in imports:
                css_urls.append(urljoin(base_url, imp))
    return css_urls


def extract_js_links(soup: BeautifulSoup, base_url: str) -> list[str]:
    """Extract all JavaScript file URLs from the page."""
    js_urls = []
    for script in soup.find_all("script", src=True):
        src = script.get("src")
        if src:
            js_urls.append(urljoin(base_url, src))
    return js_urls


def extract_image_links(soup: BeautifulSoup, base_url: str) -> list[str]:
    """Extract all image URLs from the page."""
    img_urls = []
    for img in soup.find_all("img"):
        src = img.get("src") or img.get("data-src")
        if src:
            img_urls.append(urljoin(base_url, src))
    # Also check for background images in inline styles
    for elem in soup.find_all(style=True):
        style = elem.get("style", "")
        bg_urls = re.findall(r'url\(["\']?([^"\')+)["\']?\)', style)
        for bg in bg_urls:
            img_urls.append(urljoin(base_url, bg))
    return img_urls


def extract_font_links(css_content: str, base_url: str) -> list[str]:
    """Extract font file URLs from CSS content."""
    font_urls = []
    urls = re.findall(r'url\(["\']?([^"\']+\.(?:woff2?|ttf|otf|eot))["\']?\)', css_content)
    for url in urls:
        font_urls.append(urljoin(base_url, url))
    return font_urls


def extract_colors(css_content: str) -> list[str]:
    """Extract unique color values from CSS."""
    colors = set()
    # Hex colors
    colors.update(re.findall(r'#[0-9a-fA-F]{3,8}\b', css_content))
    # RGB/RGBA
    colors.update(re.findall(r'rgba?\([^)]+\)', css_content))
    # HSL/HSLA
    colors.update(re.findall(r'hsla?\([^)]+\)', css_content))
    # CSS variables that look like colors
    color_vars = re.findall(r'(--[\w-]*(?:color|bg|background|text|accent|border)[\w-]*)\s*:\s*([^;]+)', css_content)
    for var_name, var_value in color_vars:
        colors.add(f"{var_name}: {var_value.strip()}")
    return sorted(colors)


def extract_fonts(css_content: str) -> list[str]:
    """Extract font-family declarations from CSS."""
    fonts = set()
    families = re.findall(r'font-family\s*:\s*([^;]+)', css_content)
    for family in families:
        fonts.add(family.strip().strip("'\""))
    return sorted(fonts)


def extract_css_variables(css_content: str) -> list[str]:
    """Extract CSS custom properties."""
    variables = re.findall(r'(--[\w-]+)\s*:\s*([^;]+)', css_content)
    return [f"{name}: {value.strip()}" for name, value in variables]


def extract_animations(css_content: str) -> list[str]:
    """Extract @keyframes animation names."""
    return re.findall(r'@keyframes\s+([\w-]+)', css_content)


def save_file(content: str, filepath: str) -> None:
    """Save content to file, creating directories as needed."""
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  [OK] Saved: {filepath}")


def download_file(url: str, filepath: str) -> None:
    """Download binary file."""
    try:
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        resp = requests.get(url, headers=headers, timeout=30, stream=True)
        resp.raise_for_status()
        with open(filepath, "wb") as f:
            for chunk in resp.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"  [OK] Downloaded: {filepath}")
    except Exception as e:
        print(f"  [WARN] Failed to download {url}: {e}")


def teardown(url: str, output_dir: str, include_js: bool = True,
             include_css: bool = True, include_images: bool = True) -> None:
    """Perform a complete site teardown."""

    print(f"\n{'='*60}")
    print(f"  SITE TEARDOWN: {url}")
    print(f"{'='*60}\n")

    parsed = urlparse(url)
    site_name = parsed.netloc.replace("www.", "").split(".")[0]

    # Step 1: Fetch HTML
    print("[1/6] Fetching HTML...")
    html = fetch_url(url)
    if not html:
        print("FATAL: Could not fetch the page. Exiting.")
        sys.exit(1)

    soup = BeautifulSoup(html, "html.parser")
    save_file(html, os.path.join(output_dir, "index.html"))

    # Step 2: Fetch CSS
    all_css = ""
    if include_css:
        print("\n[2/6] Fetching CSS files...")
        css_urls = extract_css_links(soup, url)
        print(f"  Found {len(css_urls)} CSS file(s)")
        for i, css_url in enumerate(css_urls):
            css_content = fetch_url(css_url)
            if css_content:
                filename = f"style_{i}.css"
                save_file(css_content, os.path.join(output_dir, "css", filename))
                all_css += css_content + "\n"

        # Also grab inline styles
        for style in soup.find_all("style"):
            if style.string:
                all_css += style.string + "\n"

    # Step 3: Fetch JavaScript
    all_js = ""
    if include_js:
        print("\n[3/6] Fetching JavaScript files...")
        js_urls = extract_js_links(soup, url)
        print(f"  Found {len(js_urls)} JS file(s)")
        for i, js_url in enumerate(js_urls):
            js_content = fetch_url(js_url)
            if js_content:
                filename = f"script_{i}.js"
                save_file(js_content, os.path.join(output_dir, "js", filename))
                all_js += js_content + "\n"

    # Step 4: Download images
    if include_images:
        print("\n[4/6] Downloading images...")
        img_urls = extract_image_links(soup, url)
        print(f"  Found {len(img_urls)} image(s)")
        for img_url in img_urls[:20]:  # Limit to 20 images
            parsed_img = urlparse(img_url)
            filename = os.path.basename(parsed_img.path) or "image.png"
            download_file(img_url, os.path.join(output_dir, "images", filename))

    # Step 5: Extract design tokens
    print("\n[5/6] Extracting design tokens...")
    tokens_report = []
    tokens_report.append(f"# Design Tokens for {url}\n")

    colors = extract_colors(all_css)
    tokens_report.append(f"\n## Colors ({len(colors)} found)\n")
    for color in colors[:50]:
        tokens_report.append(f"- `{color}`")

    fonts = extract_fonts(all_css)
    tokens_report.append(f"\n## Fonts ({len(fonts)} found)\n")
    for font in fonts:
        tokens_report.append(f"- {font}")

    css_vars = extract_css_variables(all_css)
    tokens_report.append(f"\n## CSS Variables ({len(css_vars)} found)\n")
    for var in css_vars[:100]:
        tokens_report.append(f"- `{var}`")

    animations = extract_animations(all_css)
    tokens_report.append(f"\n## Animations ({len(animations)} found)\n")
    for anim in animations:
        tokens_report.append(f"- `{anim}`")

    font_files = extract_font_links(all_css, url)
    tokens_report.append(f"\n## Font Files ({len(font_files)} found)\n")
    for font_url in font_files:
        tokens_report.append(f"- {font_url}")

    save_file("\n".join(tokens_report), os.path.join(output_dir, "design-tokens.md"))

    # Step 6: Generate teardown summary
    print("\n[6/6] Generating teardown summary...")
    summary = []
    summary.append(f"# Site Teardown: {url}\n")
    summary.append(f"**Site:** {site_name}")
    summary.append(f"**URL:** {url}")
    summary.append(f"**HTML Lines:** {len(html.splitlines())}")
    summary.append(f"**CSS Files:** {len(extract_css_links(soup, url))}")
    summary.append(f"**JS Files:** {len(extract_js_links(soup, url))}")
    summary.append(f"**Images:** {len(extract_image_links(soup, url))}")
    summary.append(f"**Colors Found:** {len(colors)}")
    summary.append(f"**Fonts Found:** {len(fonts)}")
    summary.append(f"**CSS Variables:** {len(css_vars)}")
    summary.append(f"**Animations:** {len(animations)}")
    summary.append(f"\n## File Structure\n")
    summary.append("```")
    summary.append(f"{output_dir}/")
    summary.append("  index.html          # Full page HTML")
    summary.append("  design-tokens.md    # Extracted design tokens")
    summary.append("  teardown-summary.md # This file")
    summary.append("  css/                # All CSS files")
    summary.append("  js/                 # All JavaScript files")
    summary.append("  images/             # Downloaded images")
    summary.append("```")
    summary.append(f"\n## Next Steps\n")
    summary.append("1. Read `index.html` to understand the page structure")
    summary.append("2. Read `design-tokens.md` for the color/font/spacing system")
    summary.append("3. Read CSS files for layout and animation techniques")
    summary.append("4. Read JS files for scroll/animation behavior")
    summary.append("5. Use this as a template base in Claude Code")

    save_file("\n".join(summary), os.path.join(output_dir, "teardown-summary.md"))

    print(f"\n{'='*60}")
    print(f"  TEARDOWN COMPLETE")
    print(f"  Output: {os.path.abspath(output_dir)}")
    print(f"{'='*60}\n")


def main():
    parser = argparse.ArgumentParser(
        description="Tear down a website into its HTML, CSS, JS, and design tokens."
    )
    parser.add_argument("url", help="URL of the website to tear down")
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="Output directory (default: designs/<sitename>/)"
    )
    parser.add_argument("--no-js", action="store_true", help="Skip JavaScript files")
    parser.add_argument("--no-css", action="store_true", help="Skip CSS files")
    parser.add_argument("--no-images", action="store_true", help="Skip image downloads")

    args = parser.parse_args()

    if args.output is None:
        parsed = urlparse(args.url)
        site_name = parsed.netloc.replace("www.", "").split(".")[0]
        args.output = os.path.join("designs", site_name)

    teardown(
        url=args.url,
        output_dir=args.output,
        include_js=not args.no_js,
        include_css=not args.no_css,
        include_images=not args.no_images,
    )


if __name__ == "__main__":
    main()
