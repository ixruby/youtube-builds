#!/usr/bin/env bash
# =============================================================================
# Hermes Agent + Gemma 4 Setup Script
# Installs Hermes agent and configures it to use local Ollama with Gemma 4
# =============================================================================

set -euo pipefail

BOLD="\033[1m"
GREEN="\033[32m"
YELLOW="\033[33m"
CYAN="\033[36m"
RED="\033[31m"
RESET="\033[0m"

OLLAMA_ENDPOINT="localhost:11434/v1"

echo -e "${BOLD}${CYAN}"
echo "============================================="
echo "  Hermes Agent + Gemma 4 Setup"
echo "============================================="
echo -e "${RESET}"

# ---------- Step 1: Verify Ollama ----------
echo -e "${BOLD}Step 1: Checking Ollama...${RESET}"

if ! command -v ollama &> /dev/null; then
    echo -e "${RED}Ollama is not installed. Run setup-ollama.sh first.${RESET}"
    exit 1
fi

# Check if Ollama server is running
if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo -e "${GREEN}Ollama server is running.${RESET}"
else
    echo -e "${YELLOW}Starting Ollama server...${RESET}"
    ollama serve &
    sleep 3
    if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
        echo -e "${GREEN}Ollama server started.${RESET}"
    else
        echo -e "${RED}Failed to start Ollama server. Try running 'ollama serve' manually.${RESET}"
        exit 1
    fi
fi

# List available Gemma 4 models
echo ""
echo -e "${BOLD}Available local models:${RESET}"
ollama list 2>/dev/null | grep -i "gemma" || echo -e "${YELLOW}No Gemma models found. Run setup-ollama.sh to download one.${RESET}"

# ---------- Step 2: Install / Update Hermes ----------
echo ""
echo -e "${BOLD}Step 2: Checking Hermes agent...${RESET}"

if command -v hermes &> /dev/null; then
    CURRENT_VERSION=$(hermes version 2>/dev/null || echo "unknown")
    echo -e "${GREEN}Hermes is installed: ${CURRENT_VERSION}${RESET}"
    echo -e "${YELLOW}Updating to latest version...${RESET}"
    hermes update 2>/dev/null || echo -e "${YELLOW}Update check complete.${RESET}"
else
    echo -e "${YELLOW}Hermes not found. Installing...${RESET}"
    echo ""
    echo -e "Please install Hermes from its official GitHub repository."
    echo -e "Find the curl one-liner install command and run it."
    echo ""
    echo -e "After installing, re-run this script."
    exit 1
fi

# ---------- Step 3: Configuration Instructions ----------
echo ""
echo -e "${BOLD}Step 3: Configure Hermes to use local Gemma 4${RESET}"
echo ""
echo -e "Run the following command to configure the model:"
echo -e "  ${CYAN}hermes model${RESET}"
echo ""
echo -e "When prompted:"
echo -e "  1. Scroll down and select: ${CYAN}Custom endpoint. Enter URL manually.${RESET}"
echo -e "  2. Enter URL: ${CYAN}${OLLAMA_ENDPOINT}${RESET}"
echo -e "  3. API key: ${CYAN}(leave blank, press Enter)${RESET}"
echo -e "  4. Select your Gemma 4 model from the list"
echo -e "  5. Context length: ${CYAN}auto-detect${RESET}"
echo ""
echo -e "${BOLD}Then start the agent:${RESET}"
echo -e "  ${CYAN}hermes${RESET}"
echo ""

# ---------- Step 4: Quick Test ----------
echo -e "${BOLD}Step 4: Quick connectivity test${RESET}"
echo ""

MODELS_RESPONSE=$(curl -s http://localhost:11434/v1/models 2>/dev/null || echo "FAILED")

if [ "$MODELS_RESPONSE" != "FAILED" ]; then
    echo -e "${GREEN}Ollama API is accessible at ${OLLAMA_ENDPOINT}${RESET}"
    echo -e "Available models via API:"
    echo "$MODELS_RESPONSE" | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    models = data.get('data', data.get('models', []))
    for m in models:
        name = m.get('id', m.get('name', 'unknown'))
        print(f'  - {name}')
except:
    print('  (could not parse model list)')
" 2>/dev/null || echo "  (install python3 or jq to see model list)"
else
    echo -e "${RED}Could not reach Ollama API. Make sure 'ollama serve' is running.${RESET}"
fi

echo ""
echo -e "${BOLD}${GREEN}============================================="
echo "  Hermes setup guide complete!"
echo "  Run 'hermes model' to configure, then 'hermes' to start."
echo "=============================================${RESET}"
