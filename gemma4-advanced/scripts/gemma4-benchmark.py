#!/usr/bin/env python3
"""
Gemma 4 Local Benchmark Script
Tests model performance across different task types:
- General knowledge
- Coding
- Reasoning / Math
- Creative writing
- Multimodal description (text-based simulation)

Measures tokens/second, response time, and quality indicators.
"""

import json
import sys
import time
import urllib.request
import urllib.error

OLLAMA_BASE = "http://localhost:11434"

BOLD = "\033[1m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
RED = "\033[31m"
DIM = "\033[2m"
RESET = "\033[0m"

BENCHMARKS = [
    {
        "name": "General Knowledge",
        "prompt": "Who was Alan Turing and what was his contribution to computer science? Answer in 3 sentences.",
        "max_tokens": 200,
    },
    {
        "name": "Coding",
        "prompt": "Write a Python function that checks if a string is a valid palindrome, ignoring spaces and punctuation. Include a docstring.",
        "max_tokens": 300,
    },
    {
        "name": "Math / Reasoning",
        "prompt": "A train travels 120 km in 2 hours. It then speeds up and covers the next 180 km in 1.5 hours. What is the average speed for the entire journey? Show your work.",
        "max_tokens": 250,
    },
    {
        "name": "Creative Writing",
        "prompt": "Write a 4-line poem about artificial intelligence running on a local machine, in the style of a haiku but with one extra line.",
        "max_tokens": 150,
    },
    {
        "name": "Instruction Following",
        "prompt": "List exactly 5 benefits of open-source AI models. Format each as a numbered item with a bold title followed by a one-sentence explanation.",
        "max_tokens": 300,
    },
]


def get_available_models():
    """Get list of available Ollama models."""
    try:
        req = urllib.request.urlopen(f"{OLLAMA_BASE}/api/tags", timeout=5)
        data = json.loads(req.read().decode())
        return [m.get("name", m.get("model", "")) for m in data.get("models", [])]
    except Exception:
        return []


def run_benchmark(model_name, benchmark):
    """Run a single benchmark and return results."""
    payload = json.dumps({
        "model": model_name,
        "messages": [
            {"role": "user", "content": benchmark["prompt"]}
        ],
        "stream": False,
        "options": {
            "num_predict": benchmark["max_tokens"]
        }
    }).encode("utf-8")

    req = urllib.request.Request(
        f"{OLLAMA_BASE}/api/chat",
        data=payload,
        headers={"Content-Type": "application/json"}
    )

    start_time = time.time()
    try:
        response = urllib.request.urlopen(req, timeout=300)
        data = json.loads(response.read().decode())
        elapsed = time.time() - start_time

        message = data.get("message", {})
        content = message.get("content", "")

        eval_count = data.get("eval_count", 0)
        eval_duration_ns = data.get("eval_duration", 0)
        prompt_eval_count = data.get("prompt_eval_count", 0)
        prompt_eval_duration_ns = data.get("prompt_eval_duration", 0)

        tokens_per_sec = (eval_count / (eval_duration_ns / 1e9)) if eval_duration_ns > 0 else 0
        prompt_tokens_per_sec = (prompt_eval_count / (prompt_eval_duration_ns / 1e9)) if prompt_eval_duration_ns > 0 else 0

        return {
            "success": True,
            "content": content.strip(),
            "total_time": elapsed,
            "tokens_generated": eval_count,
            "tokens_per_sec": tokens_per_sec,
            "prompt_tokens": prompt_eval_count,
            "prompt_tokens_per_sec": prompt_tokens_per_sec,
            "response_length": len(content),
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "total_time": time.time() - start_time,
        }


def select_model(models):
    """Let user select a model to benchmark."""
    gemma_models = [m for m in models if "gemma" in m.lower()]
    other_models = [m for m in models if "gemma" not in m.lower()]

    print(f"{BOLD}Available models:{RESET}")
    all_models = gemma_models + other_models
    for i, m in enumerate(all_models):
        prefix = f"  {GREEN}" if "gemma" in m.lower() else "  "
        suffix = " (Gemma)" if "gemma" in m.lower() else ""
        print(f"{prefix}{i+1}) {m}{suffix}{RESET}")

    print()
    choice = input(f"Select model [1-{len(all_models)}] or press Enter for first Gemma: ").strip()

    if choice.isdigit() and 1 <= int(choice) <= len(all_models):
        return all_models[int(choice) - 1]
    elif gemma_models:
        return gemma_models[0]
    else:
        return all_models[0]


def main():
    print(f"{BOLD}{CYAN}")
    print("=============================================")
    print("  Gemma 4 Local Benchmark")
    print("=============================================")
    print(f"{RESET}")

    # Check server
    models = get_available_models()
    if not models:
        print(f"{RED}Ollama server is not running or has no models.{RESET}")
        print(f"Start with: ollama serve")
        print(f"Download a model: ollama pull gemma4:31b")
        sys.exit(1)

    # Select model
    model = select_model(models)
    print(f"\n{GREEN}Benchmarking: {BOLD}{model}{RESET}")
    print(f"{YELLOW}Running {len(BENCHMARKS)} benchmarks...{RESET}\n")

    # Warm up (load model into memory)
    print(f"{DIM}Warming up (loading model into memory)...{RESET}")
    warmup_payload = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": "Hi"}],
        "stream": False,
        "options": {"num_predict": 5}
    }).encode("utf-8")
    try:
        warmup_req = urllib.request.Request(
            f"{OLLAMA_BASE}/api/chat",
            data=warmup_payload,
            headers={"Content-Type": "application/json"}
        )
        urllib.request.urlopen(warmup_req, timeout=120)
        print(f"{GREEN}Model loaded.{RESET}\n")
    except Exception:
        print(f"{YELLOW}Warmup may have failed, proceeding anyway...{RESET}\n")

    # Run benchmarks
    results = []
    for i, bench in enumerate(BENCHMARKS):
        print(f"{BOLD}[{i+1}/{len(BENCHMARKS)}] {bench['name']}{RESET}")
        print(f"{DIM}  Prompt: {bench['prompt'][:80]}...{RESET}")

        result = run_benchmark(model, bench)
        result["name"] = bench["name"]
        results.append(result)

        if result["success"]:
            print(f"  {GREEN}Time: {result['total_time']:.1f}s | Tokens: {result['tokens_generated']} | Speed: {result['tokens_per_sec']:.1f} tok/s{RESET}")
            # Show first 150 chars of response
            preview = result["content"][:150].replace("\n", " ")
            print(f"  {DIM}Response: {preview}...{RESET}")
        else:
            print(f"  {RED}Failed: {result.get('error', 'unknown')}{RESET}")
        print()

    # Summary
    successful = [r for r in results if r["success"]]
    if successful:
        avg_speed = sum(r["tokens_per_sec"] for r in successful) / len(successful)
        avg_time = sum(r["total_time"] for r in successful) / len(successful)
        total_tokens = sum(r["tokens_generated"] for r in successful)

        print(f"{BOLD}{CYAN}=============================================")
        print(f"  Benchmark Results: {model}")
        print(f"============================================={RESET}")
        print(f"  Tests passed: {GREEN}{len(successful)}/{len(BENCHMARKS)}{RESET}")
        print(f"  Avg speed: {CYAN}{avg_speed:.1f} tokens/sec{RESET}")
        print(f"  Avg response time: {CYAN}{avg_time:.1f}s{RESET}")
        print(f"  Total tokens generated: {CYAN}{total_tokens}{RESET}")
        print()

        print(f"{BOLD}Per-task breakdown:{RESET}")
        for r in results:
            if r["success"]:
                bar_len = int(r["tokens_per_sec"] / max(r2["tokens_per_sec"] for r2 in successful) * 30)
                bar = "#" * bar_len
                print(f"  {r['name']:25s} {r['tokens_per_sec']:6.1f} tok/s  {GREEN}{bar}{RESET}")
            else:
                print(f"  {r['name']:25s} {RED}FAILED{RESET}")
        print()


if __name__ == "__main__":
    main()
