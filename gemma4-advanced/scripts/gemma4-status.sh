#!/usr/bin/env bash
# =============================================================================
# Gemma 4 Status Checker
# Shows current state of local AI setup: Ollama, models, server, memory
# =============================================================================

set -euo pipefail

BOLD="\033[1m"
GREEN="\033[32m"
YELLOW="\033[33m"
CYAN="\033[36m"
RED="\033[31m"
RESET="\033[0m"

echo -e "${BOLD}${CYAN}"
echo "============================================="
echo "  Gemma 4 Local AI Status"
echo "============================================="
echo -e "${RESET}"

# ---------- Ollama Installation ----------
echo -e "${BOLD}[Ollama Installation]${RESET}"
if command -v ollama &> /dev/null; then
    echo -e "  Status: ${GREEN}Installed${RESET}"
    echo -e "  Version: $(ollama --version 2>/dev/null || echo 'unknown')"
else
    echo -e "  Status: ${RED}Not installed${RESET}"
    echo -e "  Install: curl -fsSL https://ollama.com/install.sh | sh"
    exit 0
fi

echo ""

# ---------- Ollama Server ----------
echo -e "${BOLD}[Ollama Server]${RESET}"
if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo -e "  Status: ${GREEN}Running${RESET}"
    echo -e "  Endpoint: http://localhost:11434"
    echo -e "  API: http://localhost:11434/v1"
else
    echo -e "  Status: ${RED}Not running${RESET}"
    echo -e "  Start with: ollama serve"
fi

echo ""

# ---------- Downloaded Models ----------
echo -e "${BOLD}[Downloaded Models]${RESET}"
ollama list 2>/dev/null | while IFS= read -r line; do
    if echo "$line" | grep -qi "gemma"; then
        echo -e "  ${GREEN}$line${RESET}"
    else
        echo -e "  $line"
    fi
done

echo ""

# ---------- Loaded Models (in memory) ----------
echo -e "${BOLD}[Currently Loaded (in memory)]${RESET}"
LOADED=$(ollama ps 2>/dev/null)
if [ -n "$LOADED" ]; then
    echo "$LOADED" | while IFS= read -r line; do
        echo -e "  $line"
    done
else
    echo -e "  ${YELLOW}No models currently loaded${RESET}"
fi

echo ""

# ---------- System Resources ----------
echo -e "${BOLD}[System Resources]${RESET}"

# OS detection
if [[ "$OSTYPE" == "darwin"* ]]; then
    MEM_BYTES=$(sysctl -n hw.memsize 2>/dev/null || echo 0)
    MEM_GB=$((MEM_BYTES / 1073741824))
    echo -e "  Platform: macOS (Apple Silicon unified memory)"
    echo -e "  Total RAM: ${CYAN}${MEM_GB} GB${RESET}"

    if [ "$MEM_GB" -ge 32 ]; then
        echo -e "  Can run: ${GREEN}All Gemma 4 models (31B, 26B, E4B, E2B)${RESET}"
    elif [ "$MEM_GB" -ge 16 ]; then
        echo -e "  Can run: ${GREEN}26B MoE, E4B, E2B${RESET} | ${YELLOW}31B may be slow${RESET}"
    else
        echo -e "  Can run: ${GREEN}E4B, E2B${RESET}"
    fi

elif [[ "$OSTYPE" == "linux-gnu"* ]] || [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "cygwin" ]]; then
    if command -v nvidia-smi &> /dev/null; then
        echo -e "  GPU Info:"
        nvidia-smi --query-gpu=name,memory.total,memory.used,memory.free --format=csv,noheader 2>/dev/null | while IFS= read -r line; do
            echo -e "    ${CYAN}$line${RESET}"
        done
        VRAM_MB=$(nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits 2>/dev/null | head -1 || echo "0")
        VRAM_GB=$((VRAM_MB / 1024))
        if [ "$VRAM_GB" -ge 24 ]; then
            echo -e "  Can run: ${GREEN}All Gemma 4 models${RESET}"
        elif [ "$VRAM_GB" -ge 16 ]; then
            echo -e "  Can run: ${GREEN}26B MoE, E4B, E2B${RESET}"
        elif [ "$VRAM_GB" -ge 8 ]; then
            echo -e "  Can run: ${GREEN}E4B, E2B${RESET}"
        else
            echo -e "  Can run: ${GREEN}E2B${RESET} | ${YELLOW}E4B may work${RESET}"
        fi
    else
        echo -e "  ${YELLOW}No Nvidia GPU detected${RESET}"
    fi
fi

echo ""

# ---------- Hermes Agent ----------
echo -e "${BOLD}[Hermes Agent]${RESET}"
if command -v hermes &> /dev/null; then
    echo -e "  Status: ${GREEN}Installed${RESET}"
    echo -e "  Version: $(hermes version 2>/dev/null || echo 'unknown')"
else
    echo -e "  Status: ${YELLOW}Not installed${RESET}"
fi

echo ""
echo -e "${BOLD}${CYAN}=============================================${RESET}"
