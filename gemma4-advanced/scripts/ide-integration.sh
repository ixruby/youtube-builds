#!/usr/bin/env bash
# =============================================================================
# Gemma 4 IDE Integration Helper
# Generates configuration snippets for connecting various IDEs and tools
# to your local Ollama instance running Gemma 4.
# =============================================================================

set -euo pipefail

BOLD="\033[1m"
GREEN="\033[32m"
YELLOW="\033[33m"
CYAN="\033[36m"
RED="\033[31m"
DIM="\033[2m"
RESET="\033[0m"

OLLAMA_ENDPOINT="http://localhost:11434/v1"

echo -e "${BOLD}${CYAN}"
echo "============================================="
echo "  Gemma 4 IDE Integration Guide"
echo "============================================="
echo -e "${RESET}"

# Detect available model
DEFAULT_MODEL="gemma4:31b"
if command -v ollama &> /dev/null; then
    GEMMA_MODEL=$(ollama list 2>/dev/null | grep -i "gemma4" | head -1 | awk '{print $1}' || echo "")
    if [ -n "$GEMMA_MODEL" ]; then
        DEFAULT_MODEL="$GEMMA_MODEL"
    fi
fi

echo -e "Detected model: ${GREEN}${DEFAULT_MODEL}${RESET}"
echo -e "Endpoint: ${GREEN}${OLLAMA_ENDPOINT}${RESET}"
echo ""

# ---------- Cursor ----------
echo -e "${BOLD}1. Cursor IDE${RESET}"
echo -e "${DIM}Settings > Models > Add Model${RESET}"
echo ""
echo -e "  Provider: ${CYAN}OpenAI Compatible${RESET}"
echo -e "  Base URL: ${CYAN}${OLLAMA_ENDPOINT}${RESET}"
echo -e "  API Key: ${CYAN}(leave empty or type 'ollama')${RESET}"
echo -e "  Model: ${CYAN}${DEFAULT_MODEL}${RESET}"
echo ""

# ---------- VS Code + Continue ----------
echo -e "${BOLD}2. VS Code + Continue Extension${RESET}"
echo -e "${DIM}~/.continue/config.json${RESET}"
echo ""
cat << VSCODE_EOF
  Add to your config.json "models" array:
  ${CYAN}{
    "model": "${DEFAULT_MODEL}",
    "title": "Gemma 4 (Local)",
    "provider": "ollama",
    "apiBase": "http://localhost:11434"
  }${RESET}
VSCODE_EOF
echo ""

# ---------- OpenAI Python SDK ----------
echo -e "${BOLD}3. OpenAI Python SDK (drop-in replacement)${RESET}"
echo ""
cat << 'PYTHON_EOF'
  from openai import OpenAI

  client = OpenAI(
      base_url="http://localhost:11434/v1",
      api_key="ollama",  # required by SDK but not used
  )

  response = client.chat.completions.create(
      model="gemma4:31b",
      messages=[
          {"role": "user", "content": "Hello, Gemma!"}
      ]
  )
  print(response.choices[0].message.content)
PYTHON_EOF
echo ""

# ---------- Claude Code / OpenClaw ----------
echo -e "${BOLD}4. Claude Code / OpenClaw / Hermes Agent${RESET}"
echo ""
echo -e "  Run: ${CYAN}hermes model${RESET}"
echo -e "  Select: ${CYAN}Custom endpoint. Enter URL manually.${RESET}"
echo -e "  URL: ${CYAN}localhost:11434/v1${RESET}"
echo -e "  API key: ${CYAN}(leave blank)${RESET}"
echo -e "  Select: ${CYAN}${DEFAULT_MODEL}${RESET}"
echo ""

# ---------- LM Studio ----------
echo -e "${BOLD}5. LM Studio${RESET}"
echo ""
echo -e "  LM Studio has its own model management."
echo -e "  Download Gemma 4 directly from the LM Studio interface."
echo -e "  It runs its own server, typically on port ${CYAN}1234${RESET}."
echo ""

# ---------- Generic curl ----------
echo -e "${BOLD}6. Generic API (curl)${RESET}"
echo ""
echo -e "  ${CYAN}curl http://localhost:11434/v1/chat/completions \\\\${RESET}"
echo -e "  ${CYAN}  -H 'Content-Type: application/json' \\\\${RESET}"
echo -e "  ${CYAN}  -d '{${RESET}"
echo -e "  ${CYAN}    \"model\": \"${DEFAULT_MODEL}\",${RESET}"
echo -e "  ${CYAN}    \"messages\": [{\"role\": \"user\", \"content\": \"Hello\"}]${RESET}"
echo -e "  ${CYAN}  }'${RESET}"
echo ""

# ---------- Environment Variables ----------
echo -e "${BOLD}7. Environment Variables (add to .bashrc/.zshrc)${RESET}"
echo ""
echo -e "  ${CYAN}export OLLAMA_HOST=http://localhost:11434${RESET}"
echo -e "  ${CYAN}export LOCAL_AI_MODEL=${DEFAULT_MODEL}${RESET}"
echo -e "  ${CYAN}export LOCAL_AI_ENDPOINT=${OLLAMA_ENDPOINT}${RESET}"
echo ""

echo -e "${BOLD}${GREEN}============================================="
echo -e "  All configurations use the same endpoint:"
echo -e "  ${OLLAMA_ENDPOINT}"
echo -e "  No API key needed (running locally)"
echo -e "=============================================${RESET}"
