#!/usr/bin/env bash
# =============================================================================
# Gemma 4 Local AI Setup Script
# Installs Ollama and downloads the appropriate Gemma 4 model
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
echo "  Gemma 4 Local AI Setup"
echo "============================================="
echo -e "${RESET}"

# ---------- Detect OS ----------
detect_os() {
    if [[ "$OSTYPE" == "darwin"* ]]; then
        echo "macos"
    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
        echo "linux"
    elif [[ "$OSTYPE" == "msys" || "$OSTYPE" == "cygwin" || "$OSTYPE" == "win32" ]]; then
        echo "windows"
    else
        echo "unknown"
    fi
}

OS=$(detect_os)
echo -e "${GREEN}Detected OS: ${OS}${RESET}"

# ---------- Check / Install Ollama ----------
install_ollama() {
    if command -v ollama &> /dev/null; then
        echo -e "${GREEN}Ollama is already installed: $(ollama --version)${RESET}"
    else
        echo -e "${YELLOW}Ollama not found. Installing...${RESET}"
        case "$OS" in
            macos|linux)
                curl -fsSL https://ollama.com/install.sh | sh
                ;;
            windows)
                echo -e "${RED}On Windows, please download Ollama from https://ollama.com/download${RESET}"
                echo "After installing, re-run this script."
                exit 1
                ;;
            *)
                echo -e "${RED}Unsupported OS. Please install Ollama manually from https://ollama.com${RESET}"
                exit 1
                ;;
        esac
    fi
}

# ---------- Detect Hardware ----------
detect_hardware() {
    echo ""
    echo -e "${BOLD}Detecting hardware...${RESET}"

    RECOMMENDED_MODEL="gemma4:e4b"
    TOTAL_MEM_GB=0

    case "$OS" in
        macos)
            TOTAL_MEM_KB=$(sysctl -n hw.memsize 2>/dev/null || echo 0)
            TOTAL_MEM_GB=$((TOTAL_MEM_KB / 1073741824))
            echo -e "  Apple Silicon unified memory: ${CYAN}${TOTAL_MEM_GB} GB${RESET}"

            if [ "$TOTAL_MEM_GB" -ge 32 ]; then
                RECOMMENDED_MODEL="gemma4:31b"
            elif [ "$TOTAL_MEM_GB" -ge 16 ]; then
                RECOMMENDED_MODEL="gemma4:26b"
            elif [ "$TOTAL_MEM_GB" -ge 8 ]; then
                RECOMMENDED_MODEL="gemma4:e4b"
            else
                RECOMMENDED_MODEL="gemma4:e2b"
            fi
            ;;
        linux|windows)
            if command -v nvidia-smi &> /dev/null; then
                VRAM_MB=$(nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits 2>/dev/null | head -1 || echo "0")
                VRAM_GB=$((VRAM_MB / 1024))
                echo -e "  Nvidia GPU VRAM: ${CYAN}${VRAM_GB} GB${RESET}"

                if [ "$VRAM_GB" -ge 24 ]; then
                    RECOMMENDED_MODEL="gemma4:31b"
                elif [ "$VRAM_GB" -ge 16 ]; then
                    RECOMMENDED_MODEL="gemma4:26b"
                elif [ "$VRAM_GB" -ge 8 ]; then
                    RECOMMENDED_MODEL="gemma4:e4b"
                else
                    RECOMMENDED_MODEL="gemma4:e2b"
                fi
            else
                echo -e "  ${YELLOW}No Nvidia GPU detected. Using system RAM estimate.${RESET}"
                if [[ "$OS" == "linux" ]]; then
                    TOTAL_MEM_KB=$(grep MemTotal /proc/meminfo 2>/dev/null | awk '{print $2}' || echo 0)
                    TOTAL_MEM_GB=$((TOTAL_MEM_KB / 1048576))
                else
                    TOTAL_MEM_GB=8  # conservative default for Windows without nvidia-smi
                fi
                echo -e "  System RAM: ${CYAN}${TOTAL_MEM_GB} GB${RESET}"
                if [ "$TOTAL_MEM_GB" -ge 32 ]; then
                    RECOMMENDED_MODEL="gemma4:26b"
                elif [ "$TOTAL_MEM_GB" -ge 16 ]; then
                    RECOMMENDED_MODEL="gemma4:e4b"
                else
                    RECOMMENDED_MODEL="gemma4:e2b"
                fi
            fi
            ;;
    esac

    echo ""
    echo -e "${GREEN}Recommended model: ${BOLD}${RECOMMENDED_MODEL}${RESET}"
}

# ---------- Model Selection ----------
select_model() {
    echo ""
    echo -e "${BOLD}Available Gemma 4 models:${RESET}"
    echo "  1) gemma4:31b   -- Dense, 31B params (best quality, needs 24GB+ VRAM / 32GB+ Mac RAM)"
    echo "  2) gemma4:26b   -- MoE, 26B params (fast + capable, needs 16GB+ VRAM / 16GB+ Mac RAM)"
    echo "  3) gemma4:e4b   -- MoE, effective 4B (phone/low-end, 3.6 GB download)"
    echo "  4) gemma4:e2b   -- MoE, effective 2B (smallest, 2.5 GB download)"
    echo ""
    echo -e "  ${CYAN}Recommended for your system: ${RECOMMENDED_MODEL}${RESET}"
    echo ""

    read -p "Select model [1-4] or press Enter for recommended: " choice

    case "$choice" in
        1) SELECTED_MODEL="gemma4:31b" ;;
        2) SELECTED_MODEL="gemma4:26b" ;;
        3) SELECTED_MODEL="gemma4:e4b" ;;
        4) SELECTED_MODEL="gemma4:e2b" ;;
        *) SELECTED_MODEL="$RECOMMENDED_MODEL" ;;
    esac

    echo -e "${GREEN}Selected: ${BOLD}${SELECTED_MODEL}${RESET}"
}

# ---------- Download & Run ----------
download_and_run() {
    echo ""
    echo -e "${BOLD}Downloading and starting ${SELECTED_MODEL}...${RESET}"
    echo -e "${YELLOW}This may take 5-15 minutes on first run.${RESET}"
    echo ""

    ollama pull "$SELECTED_MODEL"

    echo ""
    echo -e "${GREEN}${BOLD}Download complete!${RESET}"
    echo ""
    echo -e "To start chatting, run:"
    echo -e "  ${CYAN}ollama run ${SELECTED_MODEL}${RESET}"
    echo ""
    echo -e "To start the API server (for IDE/agent integration):"
    echo -e "  ${CYAN}ollama serve${RESET}"
    echo ""
    echo -e "API endpoint: ${CYAN}http://localhost:11434/v1${RESET}"
    echo ""
}

# ---------- Main ----------
install_ollama
detect_hardware
select_model
download_and_run

echo -e "${BOLD}${GREEN}============================================="
echo "  Setup complete!"
echo "=============================================${RESET}"
