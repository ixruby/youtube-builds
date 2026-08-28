#!/usr/bin/env bash
# setup-gemma.sh — Install Ollama and pull Google Gemma 4 (4B) for local use
# Usage: bash scripts/setup-gemma.sh

set -euo pipefail

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No color

MODEL="gemma4:4b"

echo "========================================"
echo "  Gemma 4 Local Setup"
echo "========================================"
echo ""

# ── Step 1: Check if Ollama is installed ──
echo -e "${YELLOW}[1/4] Checking for Ollama...${NC}"

if command -v ollama &> /dev/null; then
    OLLAMA_VERSION=$(ollama --version 2>&1 || echo "unknown")
    echo -e "${GREEN}  Ollama is installed: ${OLLAMA_VERSION}${NC}"
else
    echo -e "${RED}  Ollama is NOT installed.${NC}"
    echo ""
    echo "  Install Ollama first:"
    echo "    Windows : Download from https://ollama.com/download"
    echo "    macOS   : brew install ollama"
    echo "    Linux   : curl -fsSL https://ollama.com/install.sh | sh"
    echo ""
    exit 1
fi

# ── Step 2: Check if Ollama server is running ──
echo -e "${YELLOW}[2/4] Checking Ollama server...${NC}"

if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo -e "${GREEN}  Ollama server is running on port 11434${NC}"
else
    echo -e "${YELLOW}  Ollama server not detected. Attempting to start...${NC}"
    ollama serve &> /dev/null &
    sleep 3
    if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
        echo -e "${GREEN}  Ollama server started successfully${NC}"
    else
        echo -e "${RED}  Could not start Ollama server. Try running 'ollama serve' manually.${NC}"
        exit 1
    fi
fi

# ── Step 3: Pull the Gemma 4 model ──
echo -e "${YELLOW}[3/4] Pulling ${MODEL}...${NC}"

# Check if model is already downloaded
if ollama list 2>/dev/null | grep -q "gemma4"; then
    echo -e "${GREEN}  Model ${MODEL} is already downloaded${NC}"
else
    echo "  Downloading ${MODEL} (this may take a few minutes)..."
    ollama pull "${MODEL}"
    echo -e "${GREEN}  Model downloaded successfully${NC}"
fi

# ── Step 4: Test with a prompt ──
echo -e "${YELLOW}[4/4] Testing model with a prompt...${NC}"

RESPONSE=$(ollama run "${MODEL}" "Respond in exactly one sentence: What are you?" 2>&1)

if [ -n "${RESPONSE}" ]; then
    echo -e "${GREEN}  Model responded:${NC}"
    echo "  ${RESPONSE}"
else
    echo -e "${RED}  Model did not respond. Something may be wrong.${NC}"
    exit 1
fi

# ── Done ──
echo ""
echo "========================================"
echo -e "${GREEN}  Setup complete!${NC}"
echo "========================================"
echo ""
echo "  Quick commands:"
echo "    ollama run ${MODEL}              — Interactive chat"
echo "    python scripts/gemma-chat.py     — Python chat client"
echo "    python scripts/gemma-vision.py   — Image analysis"
echo ""
echo "  API endpoint: http://localhost:11434"
echo ""
