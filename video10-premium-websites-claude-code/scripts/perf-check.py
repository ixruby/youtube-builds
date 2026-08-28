"""
Performance Checker for Premium Websites

Checks for common performance issues mentioned in the video:
- Heavy video files
- Uncompressed images
- Missing preload hints
- Missing lazy loading
- Missing reduced-motion support
- Excessive animations

Usage:
    python perf-check.py <site-directory>
    python perf-check.py ./site
"""

import sys
import os
import re
from pathlib import Path


def check_file_sizes(site_dir: Path) -> list:
    """Check for oversized assets."""
    issues = []
    warnings = []

    for f in site_dir.rglob("*"):
        if not f.is_file():
            continue
        size_mb = f.stat().st_size / (1024 * 1024)

        if f.suffix.lower() in {".mp4", ".webm", ".mov"}:
            if size_mb > 10:
                issues.append(f"[CRITICAL] Video too large: {f.name} ({size_mb:.1f}MB) -- compress or extract to frames")
            elif size_mb > 5:
                warnings.append(f"[WARN] Large video: {f.name} ({size_mb:.1f}MB) -- consider compressing")

        elif f.suffix.lower() in {".jpg", ".jpeg", ".png", ".gif", ".webp"}:
            if size_mb > 2:
                issues.append(f"[CRITICAL] Image too large: {f.name} ({size_mb:.1f}MB) -- compress and resize")
            elif size_mb > 0.5:
                warnings.append(f"[WARN] Large image: {f.name} ({size_mb:.1f}MB) -- consider WebP format")

        elif f.suffix.lower() in {".css", ".js"}:
            if size_mb > 0.5:
                warnings.append(f"[WARN] Large script/style: {f.name} ({size_mb:.1f}MB) -- consider minifying")

    return issues + warnings


def check_html(site_dir: Path) -> list:
    """Check HTML files for performance best practices."""
    issues = []

    for html_file in site_dir.glob("*.html"):
        content = html_file.read_text(encoding="utf-8", errors="ignore")

        # Check for preload hints
        if "<video" in content and "preload" not in content.split("<video")[0]:
            issues.append(f"[WARN] {html_file.name}: Video found but no <link rel='preload'> for it in <head>")

        # Check for lazy loading on images
        img_tags = re.findall(r"<img[^>]+>", content)
        for img in img_tags:
            if "loading=" not in img and "hero" not in img.lower():
                issues.append(f"[WARN] {html_file.name}: Image without loading='lazy': {img[:60]}...")

        # Check for font preconnect
        if "fonts.googleapis.com" in content:
            if "preconnect" not in content:
                issues.append(f"[WARN] {html_file.name}: Google Fonts used but no <link rel='preconnect'>")

        # Check viewport meta
        if "viewport" not in content:
            issues.append(f"[CRITICAL] {html_file.name}: Missing viewport meta tag")

    return issues


def check_css(site_dir: Path) -> list:
    """Check CSS for performance patterns."""
    issues = []

    for css_file in site_dir.glob("*.css"):
        content = css_file.read_text(encoding="utf-8", errors="ignore")

        # Check for prefers-reduced-motion
        if "animation" in content and "prefers-reduced-motion" not in content:
            issues.append(f"[WARN] {css_file.name}: Animations used but no prefers-reduced-motion media query")

        # Check for will-change overuse
        will_change_count = content.count("will-change")
        if will_change_count > 5:
            issues.append(f"[WARN] {css_file.name}: Excessive will-change usage ({will_change_count} instances) -- can cause memory issues")

    return issues


def check_js(site_dir: Path) -> list:
    """Check JavaScript for performance patterns."""
    issues = []

    for js_file in site_dir.glob("*.js"):
        content = js_file.read_text(encoding="utf-8", errors="ignore")

        # Check for requestAnimationFrame usage with scroll
        if "scroll" in content and "requestAnimationFrame" not in content:
            issues.append(f"[WARN] {js_file.name}: Scroll listener without requestAnimationFrame -- can cause jank")

        # Check for IntersectionObserver
        if "getBoundingClientRect" in content and "IntersectionObserver" not in content:
            issues.append(f"[INFO] {js_file.name}: Uses getBoundingClientRect -- consider IntersectionObserver for better performance")

    return issues


def main():
    if len(sys.argv) < 2:
        print("Usage: python perf-check.py <site-directory>")
        sys.exit(1)

    site_dir = Path(sys.argv[1]).resolve()
    if not site_dir.exists():
        print(f"[ERROR] Directory not found: {site_dir}")
        sys.exit(1)

    print("=" * 60)
    print("  Premium Website Performance Checker")
    print("=" * 60)
    print(f"\nChecking: {site_dir}\n")

    all_issues = []
    all_issues.extend(check_file_sizes(site_dir))
    all_issues.extend(check_html(site_dir))
    all_issues.extend(check_css(site_dir))
    all_issues.extend(check_js(site_dir))

    if not all_issues:
        print("[PASS] No performance issues detected!")
    else:
        critical = [i for i in all_issues if "[CRITICAL]" in i]
        warnings = [i for i in all_issues if "[WARN]" in i]
        info = [i for i in all_issues if "[INFO]" in i]

        if critical:
            print(f"\n--- Critical ({len(critical)}) ---")
            for issue in critical:
                print(f"  {issue}")

        if warnings:
            print(f"\n--- Warnings ({len(warnings)}) ---")
            for issue in warnings:
                print(f"  {issue}")

        if info:
            print(f"\n--- Info ({len(info)}) ---")
            for issue in info:
                print(f"  {issue}")

        print(f"\n--- Summary ---")
        print(f"  Critical: {len(critical)}")
        print(f"  Warnings: {len(warnings)}")
        print(f"  Info:     {len(info)}")

    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
