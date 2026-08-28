#!/bin/bash
# stitch-to-project.sh
# Downloads a Stitch export ZIP and sets up a project structure for development.
#
# Usage:
#   ./stitch-to-project.sh <zip-path-or-url> <project-name>
#
# Example:
#   ./stitch-to-project.sh ./stitch-export.zip my-dashboard
#   ./stitch-to-project.sh https://example.com/export.zip my-dashboard

set -euo pipefail

ZIP_SOURCE="${1:?Usage: stitch-to-project.sh <zip-path-or-url> <project-name>}"
PROJECT_NAME="${2:?Usage: stitch-to-project.sh <zip-path-or-url> <project-name>}"
PROJECT_DIR="$(pwd)/${PROJECT_NAME}"

echo "=== Stitch to Project Setup ==="
echo "Source: ${ZIP_SOURCE}"
echo "Project: ${PROJECT_DIR}"
echo ""

# Create project structure
mkdir -p "${PROJECT_DIR}"/{src,public,designs,assets}

# Download or copy the ZIP
TEMP_DIR=$(mktemp -d)
if [[ "${ZIP_SOURCE}" == http* ]]; then
    echo "[1/5] Downloading export..."
    curl -sL "${ZIP_SOURCE}" -o "${TEMP_DIR}/export.zip"
else
    echo "[1/5] Copying export..."
    cp "${ZIP_SOURCE}" "${TEMP_DIR}/export.zip"
fi

# Extract
echo "[2/5] Extracting..."
unzip -q "${TEMP_DIR}/export.zip" -d "${TEMP_DIR}/extracted"

# Move design files
echo "[3/5] Organizing files..."

# Move HTML files to designs/ for reference
find "${TEMP_DIR}/extracted" -name "*.html" -exec cp {} "${PROJECT_DIR}/designs/" \;

# Move images to assets/
find "${TEMP_DIR}/extracted" \( -name "*.png" -o -name "*.jpg" -o -name "*.jpeg" -o -name "*.svg" -o -name "*.gif" -o -name "*.webp" \) -exec cp {} "${PROJECT_DIR}/assets/" \;

# Move CSS files
find "${TEMP_DIR}/extracted" -name "*.css" -exec cp {} "${PROJECT_DIR}/designs/" \;

# Look for design.md
DESIGN_MD=$(find "${TEMP_DIR}/extracted" -name "design.md" -o -name "design-system.md" | head -1)
if [[ -n "${DESIGN_MD}" ]]; then
    cp "${DESIGN_MD}" "${PROJECT_DIR}/design.md"
    echo "    Found design.md blueprint"
else
    echo "    No design.md found in export (you can export it separately from Stitch)"
fi

# Create a basic project README
echo "[4/5] Creating project files..."
cat > "${PROJECT_DIR}/README.md" << 'HEREDOC'
# Project Name

Built from a Google Stitch design export.

## Structure

- `designs/` -- Original Stitch HTML/CSS exports (reference)
- `assets/` -- Images and media from the design
- `design.md` -- Design system blueprint (if exported)
- `src/` -- Your application source code
- `public/` -- Static public files

## Getting Started

1. Review the designs in `designs/` to understand the layout
2. Read `design.md` for the design system (colors, typography, spacing)
3. Build your app in `src/` using the design as reference
4. Copy needed assets from `assets/` to `public/`

HEREDOC

# Cleanup
echo "[5/5] Cleaning up..."
rm -rf "${TEMP_DIR}"

echo ""
echo "Done! Project created at: ${PROJECT_DIR}"
echo ""
echo "Next steps:"
echo "  1. cd ${PROJECT_DIR}"
echo "  2. Review designs/ for the Stitch export"
echo "  3. Read design.md for the design blueprint"
echo "  4. Start building in src/"
