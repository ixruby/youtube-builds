#!/usr/bin/env python3
"""
Gemma 4 Local Chat Client
A simple terminal chat interface for Gemma 4 via Ollama.
Supports streaming responses, conversation history, and system prompts.

Usage:
    python gemma4-chat.py                    # Default model (gemma4:31b)
    python gemma4-chat.py gemma4:26b         # Specify model
    python gemma4-chat.py gemma4:e4b         # Use smaller model
"""

import json
import sys
import urllib.request
import urllib.error

OLLAMA_BASE = "http://localhost:11434"
DEFAULT_MODEL = "gemma4:31b"

BOLD = "\033[1m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
RED = "\033[31m"
DIM = "\033[2m"
RESET = "\033[0m"

SYSTEM_PROMPT = (
    "You are a helpful, knowledgeable AI assistant running locally via Ollama. "
    "You are Gemma 4, an open-source model by Google. Be concise, accurate, and helpful. "
    "If you don't know something, say so honestly."
)

HELP_TEXT = f"""
{BOLD}Commands:{RESET}
  /help       - Show this help message
  /clear      - Clear conversation history
  /system     - Change system prompt
  /model      - Switch model
  /models     - List available models
  /info       - Show current session info
  /quit       - Exit the chat

{BOLD}Tips:{RESET}
  - Press Ctrl+C to cancel a generation
  - Conversation history is maintained until /clear
  - Longer history = slower responses (more context to process)
"""


def check_server():
    """Verify Ollama server is running."""
    try:
        urllib.request.urlopen(f"{OLLAMA_BASE}/api/tags", timeout=5)
        return True
    except Exception:
        return False


def list_models():
    """List available models."""
    try:
        req = urllib.request.urlopen(f"{OLLAMA_BASE}/api/tags", timeout=5)
        data = json.loads(req.read().decode())
        models = data.get("models", [])
        return [m.get("name", m.get("model", "")) for m in models]
    except Exception:
        return []


def chat_stream(model, messages):
    """Send a chat request and stream the response."""
    payload = json.dumps({
        "model": model,
        "messages": messages,
        "stream": True,
    }).encode("utf-8")

    req = urllib.request.Request(
        f"{OLLAMA_BASE}/api/chat",
        data=payload,
        headers={"Content-Type": "application/json"}
    )

    full_response = ""
    try:
        response = urllib.request.urlopen(req, timeout=300)

        for line in response:
            if not line.strip():
                continue
            try:
                chunk = json.loads(line.decode())
                content = chunk.get("message", {}).get("content", "")
                if content:
                    print(content, end="", flush=True)
                    full_response += content

                if chunk.get("done", False):
                    # Print stats
                    eval_count = chunk.get("eval_count", 0)
                    eval_duration = chunk.get("eval_duration", 0)
                    if eval_duration > 0:
                        speed = eval_count / (eval_duration / 1e9)
                        print(f"\n{DIM}[{eval_count} tokens, {speed:.1f} tok/s]{RESET}")
                    else:
                        print()
                    break
            except json.JSONDecodeError:
                continue

    except KeyboardInterrupt:
        print(f"\n{YELLOW}[Generation cancelled]{RESET}")
    except Exception as e:
        print(f"\n{RED}Error: {e}{RESET}")

    return full_response


def main():
    # Parse model from args
    model = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_MODEL

    print(f"{BOLD}{CYAN}")
    print("=============================================")
    print("  Gemma 4 Local Chat")
    print("=============================================")
    print(f"{RESET}")

    # Check server
    if not check_server():
        print(f"{RED}Ollama server is not running.{RESET}")
        print(f"Start it with: ollama serve")
        sys.exit(1)

    # Verify model exists
    available = list_models()
    if model not in available:
        print(f"{YELLOW}Model '{model}' not found locally.{RESET}")
        if available:
            gemma_models = [m for m in available if "gemma" in m.lower()]
            if gemma_models:
                model = gemma_models[0]
                print(f"{GREEN}Using: {model}{RESET}")
            else:
                model = available[0]
                print(f"{GREEN}Using: {model}{RESET}")
        else:
            print(f"{RED}No models available. Download one: ollama pull gemma4:31b{RESET}")
            sys.exit(1)

    print(f"  Model: {CYAN}{model}{RESET}")
    print(f"  Type /help for commands, /quit to exit")
    print()

    # Conversation history
    system_prompt = SYSTEM_PROMPT
    messages = [{"role": "system", "content": system_prompt}]
    turn_count = 0

    while True:
        try:
            user_input = input(f"{GREEN}You > {RESET}").strip()
        except (KeyboardInterrupt, EOFError):
            print(f"\n{YELLOW}Goodbye!{RESET}")
            break

        if not user_input:
            continue

        # Handle commands
        if user_input.startswith("/"):
            cmd = user_input.lower().split()[0]

            if cmd == "/quit" or cmd == "/exit":
                print(f"{YELLOW}Goodbye!{RESET}")
                break

            elif cmd == "/help":
                print(HELP_TEXT)

            elif cmd == "/clear":
                messages = [{"role": "system", "content": system_prompt}]
                turn_count = 0
                print(f"{GREEN}Conversation cleared.{RESET}")

            elif cmd == "/system":
                new_prompt = user_input[7:].strip()
                if new_prompt:
                    system_prompt = new_prompt
                    messages[0] = {"role": "system", "content": system_prompt}
                    print(f"{GREEN}System prompt updated.{RESET}")
                else:
                    print(f"Current system prompt: {DIM}{system_prompt}{RESET}")
                    print(f"Usage: /system <new prompt>")

            elif cmd == "/model":
                new_model = user_input[6:].strip()
                if new_model:
                    if new_model in available:
                        model = new_model
                        print(f"{GREEN}Switched to: {model}{RESET}")
                    else:
                        print(f"{RED}Model not found: {new_model}{RESET}")
                        print(f"Available: {', '.join(available)}")
                else:
                    print(f"Current model: {CYAN}{model}{RESET}")
                    print(f"Usage: /model <model-name>")

            elif cmd == "/models":
                current_models = list_models()
                for m in current_models:
                    marker = f" {GREEN}<-- current{RESET}" if m == model else ""
                    print(f"  {m}{marker}")

            elif cmd == "/info":
                print(f"  Model: {CYAN}{model}{RESET}")
                print(f"  System prompt: {DIM}{system_prompt[:80]}...{RESET}")
                print(f"  Turns: {turn_count}")
                print(f"  Messages in context: {len(messages)}")

            else:
                print(f"{YELLOW}Unknown command. Type /help for available commands.{RESET}")

            continue

        # Send message
        messages.append({"role": "user", "content": user_input})
        print(f"{CYAN}Gemma > {RESET}", end="", flush=True)

        response = chat_stream(model, messages)

        if response:
            messages.append({"role": "assistant", "content": response})
            turn_count += 1


if __name__ == "__main__":
    main()
