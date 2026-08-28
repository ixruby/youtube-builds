"""
gemma-chat.py — Interactive chat with Google Gemma 4 via Ollama API

Usage:
    python scripts/gemma-chat.py
    python scripts/gemma-chat.py --model gemma4:26b

Requires:
    - Ollama running locally (http://localhost:11434)
    - Gemma 4 model pulled (ollama pull gemma4:4b)
"""

import argparse
import json
import sys

import requests

OLLAMA_BASE = "http://localhost:11434"
DEFAULT_MODEL = "gemma4:4b"
SYSTEM_PROMPT = (
    "You are a helpful AI assistant running locally via Gemma 4. "
    "Be concise and direct. Format code blocks with triple backticks."
)


def check_ollama():
    """Verify Ollama is running and the model is available."""
    try:
        resp = requests.get(f"{OLLAMA_BASE}/api/tags", timeout=5)
        resp.raise_for_status()
        return True
    except (requests.ConnectionError, requests.Timeout):
        return False


def chat_stream(model: str, messages: list[dict]) -> str:
    """Send a chat request and stream the response token by token."""
    payload = {
        "model": model,
        "messages": messages,
        "stream": True,
    }

    try:
        resp = requests.post(
            f"{OLLAMA_BASE}/api/chat",
            json=payload,
            stream=True,
            timeout=300,
        )
        resp.raise_for_status()
    except requests.ConnectionError:
        print("\n[Error] Cannot connect to Ollama. Is it running?")
        print("  Start it with: ollama serve")
        sys.exit(1)
    except requests.HTTPError as e:
        print(f"\n[Error] Ollama returned an error: {e}")
        sys.exit(1)

    full_response = ""
    for line in resp.iter_lines():
        if not line:
            continue
        try:
            chunk = json.loads(line)
            token = chunk.get("message", {}).get("content", "")
            if token:
                print(token, end="", flush=True)
                full_response += token
            if chunk.get("done", False):
                break
        except json.JSONDecodeError:
            continue

    print()  # Newline after response
    return full_response


def main():
    parser = argparse.ArgumentParser(description="Chat with Gemma 4 locally via Ollama")
    parser.add_argument(
        "--model", "-m",
        default=DEFAULT_MODEL,
        help=f"Model to use (default: {DEFAULT_MODEL})",
    )
    args = parser.parse_args()

    # Check connection
    if not check_ollama():
        print("[Error] Ollama is not running at", OLLAMA_BASE)
        print("  Install: https://ollama.com")
        print("  Start:   ollama serve")
        sys.exit(1)

    print("=" * 50)
    print(f"  Gemma 4 Chat  |  Model: {args.model}")
    print("=" * 50)
    print("Type your message and press Enter.")
    print("Commands: 'quit' to exit, 'clear' to reset conversation.\n")

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        if not user_input:
            continue

        if user_input.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break

        if user_input.lower() == "clear":
            messages = [{"role": "system", "content": SYSTEM_PROMPT}]
            print("[Conversation cleared]\n")
            continue

        messages.append({"role": "user", "content": user_input})

        print("Gemma: ", end="", flush=True)
        response = chat_stream(args.model, messages)

        messages.append({"role": "assistant", "content": response})
        print()


if __name__ == "__main__":
    main()
