#!/usr/bin/env python3
"""
Gemma 4 Local API Test Script
Tests the Ollama API endpoint and runs a sample inference.
Useful for verifying your setup works before integrating with agents/IDEs.
"""

import json
import sys
import time
import urllib.request
import urllib.error

OLLAMA_BASE = "http://localhost:11434"
OLLAMA_API = f"{OLLAMA_BASE}/v1"

BOLD = "\033[1m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
RED = "\033[31m"
RESET = "\033[0m"


def check_server():
    """Check if Ollama server is running."""
    print(f"{BOLD}[1/4] Checking Ollama server...{RESET}")
    try:
        req = urllib.request.urlopen(f"{OLLAMA_BASE}/api/tags", timeout=5)
        data = json.loads(req.read().decode())
        models = data.get("models", [])
        print(f"  {GREEN}Server is running{RESET}")
        print(f"  {len(models)} model(s) available")
        return models
    except urllib.error.URLError:
        print(f"  {RED}Server is not running{RESET}")
        print(f"  Start it with: ollama serve")
        return None
    except Exception as e:
        print(f"  {RED}Error: {e}{RESET}")
        return None


def find_gemma_models(models):
    """Find Gemma 4 models in the available list."""
    print(f"\n{BOLD}[2/4] Looking for Gemma 4 models...{RESET}")
    gemma_models = []
    for m in models:
        name = m.get("name", m.get("model", ""))
        if "gemma" in name.lower():
            size_bytes = m.get("size", 0)
            size_gb = round(size_bytes / (1024**3), 1) if size_bytes else "?"
            print(f"  {GREEN}Found: {name} ({size_gb} GB){RESET}")
            gemma_models.append(name)
        else:
            print(f"  {YELLOW}Other: {name}{RESET}")

    if not gemma_models:
        print(f"  {YELLOW}No Gemma models found. Download one with: ollama pull gemma4:31b{RESET}")

    return gemma_models


def test_openai_compatible_api():
    """Test the OpenAI-compatible API endpoint."""
    print(f"\n{BOLD}[3/4] Testing OpenAI-compatible API endpoint...{RESET}")
    try:
        req = urllib.request.urlopen(f"{OLLAMA_API}/models", timeout=5)
        data = json.loads(req.read().decode())
        models = data.get("data", [])
        print(f"  {GREEN}API endpoint works: {OLLAMA_API}{RESET}")
        print(f"  Models available via API: {len(models)}")
        for m in models:
            model_id = m.get("id", "unknown")
            print(f"    - {model_id}")
        return True
    except Exception as e:
        print(f"  {RED}API endpoint not responding: {e}{RESET}")
        return False


def test_inference(model_name):
    """Run a test inference with the model."""
    print(f"\n{BOLD}[4/4] Running test inference with {model_name}...{RESET}")
    print(f"  Prompt: 'What is 2 + 2? Answer in one word.'")
    print(f"  {YELLOW}(This may take a moment on first run as the model loads into memory){RESET}")

    payload = json.dumps({
        "model": model_name,
        "messages": [
            {"role": "user", "content": "What is 2 + 2? Answer in one word."}
        ],
        "stream": False,
        "options": {
            "num_predict": 50
        }
    }).encode("utf-8")

    req = urllib.request.Request(
        f"{OLLAMA_BASE}/api/chat",
        data=payload,
        headers={"Content-Type": "application/json"}
    )

    start_time = time.time()
    try:
        response = urllib.request.urlopen(req, timeout=120)
        data = json.loads(response.read().decode())
        elapsed = time.time() - start_time

        message = data.get("message", {})
        content = message.get("content", "(no response)")

        eval_count = data.get("eval_count", 0)
        eval_duration_ns = data.get("eval_duration", 0)
        tokens_per_sec = (eval_count / (eval_duration_ns / 1e9)) if eval_duration_ns > 0 else 0

        print(f"\n  {GREEN}Response: {content.strip()}{RESET}")
        print(f"  Time: {elapsed:.1f}s")
        if tokens_per_sec > 0:
            print(f"  Speed: {tokens_per_sec:.1f} tokens/sec")
        if eval_count > 0:
            print(f"  Tokens generated: {eval_count}")
        return True

    except urllib.error.URLError as e:
        print(f"  {RED}Inference failed: {e}{RESET}")
        return False
    except Exception as e:
        print(f"  {RED}Error: {e}{RESET}")
        return False


def main():
    print(f"{BOLD}{CYAN}")
    print("=============================================")
    print("  Gemma 4 Local API Test")
    print("=============================================")
    print(f"{RESET}")

    # Step 1: Check server
    models = check_server()
    if models is None:
        sys.exit(1)

    # Step 2: Find Gemma models
    gemma_models = find_gemma_models(models)

    # Step 3: Test OpenAI-compatible API
    api_works = test_openai_compatible_api()

    # Step 4: Test inference
    if gemma_models:
        # Prefer the largest Gemma 4 model available
        preferred_order = ["gemma4:31b", "gemma4:26b", "gemma4:e4b", "gemma4:e2b"]
        test_model = gemma_models[0]  # default to first found
        for preferred in preferred_order:
            if preferred in gemma_models:
                test_model = preferred
                break
        test_inference(test_model)
    elif models:
        # Use any available model for testing
        test_model = models[0].get("name", models[0].get("model", ""))
        if test_model:
            print(f"\n{YELLOW}No Gemma model found, testing with: {test_model}{RESET}")
            test_inference(test_model)
    else:
        print(f"\n{YELLOW}No models available for inference test.{RESET}")

    # Summary
    print(f"\n{BOLD}{CYAN}=============================================")
    print("  Summary")
    print(f"============================================={RESET}")
    print(f"  Server: {'running' if models is not None else 'NOT running'}")
    print(f"  Gemma models: {len(gemma_models)}")
    print(f"  API endpoint: {'working' if api_works else 'NOT working'}")
    print(f"  Endpoint URL: {OLLAMA_API}")
    print(f"  No API key needed (local)")
    print()

    if api_works and gemma_models:
        print(f"  {GREEN}Ready for IDE/agent integration!{RESET}")
        print(f"  Use endpoint: {CYAN}{OLLAMA_API}{RESET}")
        print(f"  Model name: {CYAN}{gemma_models[0]}{RESET}")
    print()


if __name__ == "__main__":
    main()
