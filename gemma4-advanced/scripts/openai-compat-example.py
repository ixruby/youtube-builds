#!/usr/bin/env python3
"""
Gemma 4 via OpenAI-Compatible API
Demonstrates using the OpenAI Python SDK as a drop-in replacement
to talk to Gemma 4 running locally via Ollama.

This works because Ollama exposes an OpenAI-compatible API at localhost:11434/v1.
Any tool or library that supports the OpenAI API format can use local models
with zero code changes -- just change the base_url.

Prerequisites:
    pip install openai
    ollama serve  (must be running)
    ollama pull gemma4:31b  (or your preferred variant)
"""

import sys

try:
    from openai import OpenAI
except ImportError:
    print("Install the openai package: pip install openai")
    sys.exit(1)


def main():
    model = sys.argv[1] if len(sys.argv) > 1 else "gemma4:31b"

    # Point the OpenAI SDK at your local Ollama instance
    client = OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama",  # Required by SDK but not validated locally
    )

    print(f"Using model: {model}")
    print(f"Endpoint: http://localhost:11434/v1")
    print("-" * 50)

    # ---------- Example 1: Simple completion ----------
    print("\n[Example 1] Simple question:")
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": "What are 3 benefits of running AI models locally?"}
        ],
    )
    print(response.choices[0].message.content)

    # ---------- Example 2: System prompt + multi-turn ----------
    print("\n" + "-" * 50)
    print("\n[Example 2] Multi-turn conversation with system prompt:")

    messages = [
        {"role": "system", "content": "You are a Python expert. Give concise, practical answers with code examples."},
        {"role": "user", "content": "How do I read a JSON file in Python?"},
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
    )
    assistant_reply = response.choices[0].message.content
    print(f"Assistant: {assistant_reply}")

    # Follow-up
    messages.append({"role": "assistant", "content": assistant_reply})
    messages.append({"role": "user", "content": "Now how do I write back to JSON with pretty printing?"})

    response = client.chat.completions.create(
        model=model,
        messages=messages,
    )
    print(f"\nFollow-up: {response.choices[0].message.content}")

    # ---------- Example 3: Streaming ----------
    print("\n" + "-" * 50)
    print("\n[Example 3] Streaming response:")

    stream = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": "Write a 4-line poem about local AI."}
        ],
        stream=True,
    )

    for chunk in stream:
        content = chunk.choices[0].delta.content
        if content:
            print(content, end="", flush=True)
    print("\n")

    print("-" * 50)
    print("All examples completed successfully!")
    print(f"Your local Gemma 4 is fully compatible with the OpenAI SDK.")


if __name__ == "__main__":
    main()
