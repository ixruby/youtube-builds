#!/bin/bash
# ==========================================
# Site Clone Pipeline
# ==========================================
# One-command site cloning for Claude Code frontend design workflow.
#
# Usage:
#   bash clone-site.sh <url> [name]
#
# Example:
#   bash clone-site.sh https://openhands.ai openhands
#
# This script:
# 1. Runs the Python teardown to grab HTML/CSS/JS/images
# 2. Generates a Claude Code prompt file for the clone
# 3. Creates a template project ready for customization

set -e

URL="${1:?Usage: clone-site.sh <url> [name]}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

# Parse site name from URL if not provided
if [ -z "$2" ]; then
    NAME=$(echo "$URL" | sed 's|https\?://||' | sed 's|www\.||' | cut -d'.' -f1 | cut -d'/' -f1)
else
    NAME="$2"
fi

OUTPUT_DIR="$PROJECT_DIR/designs/$NAME"

echo ""
echo "======================================"
echo "  SITE CLONE PIPELINE"
echo "  URL:  $URL"
echo "  Name: $NAME"
echo "  Out:  $OUTPUT_DIR"
echo "======================================"
echo ""

# Step 1: Run teardown
echo "[1/3] Running site teardown..."
python "$SCRIPT_DIR/teardown.py" "$URL" --output "$OUTPUT_DIR"

# Step 2: Generate Claude Code prompt
echo ""
echo "[2/3] Generating Claude Code prompt..."

cat > "$OUTPUT_DIR/claude-prompt.md" << 'PROMPT_EOF'
# Site Clone Task

I've torn down a website and extracted its HTML, CSS, JavaScript, images, and design tokens.

## Files Available
- `index.html` -- Full page HTML source
- `design-tokens.md` -- Extracted colors, fonts, CSS variables, animations
- `css/` -- All CSS stylesheets
- `js/` -- All JavaScript files
- `images/` -- Downloaded images

## Your Task

1. **Read** `index.html` to understand the page structure
2. **Read** `design-tokens.md` for the design system
3. **Read** the CSS files for styling techniques
4. **Read** the JS files for animation/interaction patterns
5. **Recreate** this page as a clean, modern template using:
   - Semantic HTML5
   - Tailwind CSS (or clean custom CSS)
   - Vanilla JS or GSAP for animations
6. **Document** every technique you find interesting in a `TECHNIQUES.md` file

## Rules
- Match the visual output as closely as possible
- Use the same fonts (load from Google Fonts if available)
- Recreate animations and scroll effects
- Make it responsive (mobile-first)
- Use the extracted color palette
- Add comments explaining each technique

PROMPT_EOF

echo "  [OK] Saved: $OUTPUT_DIR/claude-prompt.md"

# Step 3: Create template scaffold
echo ""
echo "[3/3] Creating template scaffold..."

mkdir -p "$OUTPUT_DIR/template/src"

cat > "$OUTPUT_DIR/template/package.json" << EOF
{
  "name": "${NAME}-clone",
  "version": "1.0.0",
  "scripts": {
    "dev": "npx serve src -l 3001",
    "build": "cp -r src dist"
  },
  "devDependencies": {
    "serve": "^14.2.4"
  }
}
EOF

echo "  [OK] Created template scaffold"

echo ""
echo "======================================"
echo "  CLONE COMPLETE!"
echo ""
echo "  Next steps:"
echo "  1. cd $OUTPUT_DIR"
echo "  2. Open Claude Code"
echo "  3. Paste the contents of claude-prompt.md"
echo "  4. Point it to the teardown files"
echo "======================================"
echo ""
