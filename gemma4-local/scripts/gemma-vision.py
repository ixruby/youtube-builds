"""
gemma-vision.py — Analyze images with Google Gemma 4 via Ollama API

Usage:
    python scripts/gemma-vision.py image.jpg
    python scripts/gemma-vision.py screenshot.png --prompt "What text is in this image?"
    python scripts/gemma-vision.py chart.png --prompt "Summarize this chart" --model gemma4:26b

Requires:
    - Ollama running locally (http://localhost:11434)
    - Gemma 4 model pulled (ollama pull gemma4:4b)
    - Pillow (pip install Pillow)
"""

import argparse
import base64
import json
import sys
from pathlib import Path

import requests

try:
    from PIL import Image
except ImportError:
    Image = None

OLLAMA_BASE = "http://localhost:11434"
DEFAULT_MODEL = "gemma4:4b"
DEFAULT_PROMPT = "Describe this image in detail. Include any text, objects, colors, and layout you can identify."

SUPPORTED_FORMATS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp", ".tiff"}


def check_ollama() -> bool:
    """Verify Ollama is running."""
    try:
        resp = requests.get(f"{OLLAMA_BASE}/api/tags", timeout=5)
        resp.raise_for_status()
        return True
    except (requests.ConnectionError, requests.Timeout):
        return False


def encode_image(image_path: str) -> str:
    """Read an image file and return its base64 encoding."""
    path = Path(image_path)

    if not path.exists():
        print(f"[Error] File not found: {image_path}")
        sys.exit(1)

    if path.suffix.lower() not in SUPPORTED_FORMATS:
        print(f"[Error] Unsupported format: {path.suffix}")
        print(f"  Supported: {', '.join(sorted(SUPPORTED_FORMATS))}")
        sys.exit(1)

    # Validate it is a real image
    if Image is not None:
        try:
            img = Image.open(path)
            img.verify()
            width, height = Image.open(path).size
            print(f"  Image: {path.name} ({width}x{height}, {path.suffix.upper()})")
        except Exception:
            print(f"[Error] File is not a valid image: {image_path}")
            sys.exit(1)
    else:
        file_size = path.stat().st_size
        print(f"  Image: {path.name} ({file_size:,} bytes)")
        print("  (Install Pillow for image validation: pip install Pillow)")

    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def analyze_image(model: str, image_b64: str, prompt: str) -> str:
    """Send an image to Gemma 4 for analysis and stream the response."""
    payload = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": prompt,
                "images": [image_b64],
            }
        ],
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
    parser = argparse.ArgumentParser(
        description="Analyze images with Gemma 4 locally via Ollama"
    )
    parser.add_argument(
        "image",
        help="Path to the image file (jpg, png, webp, etc.)",
    )
    parser.add_argument(
        "--prompt", "-p",
        default=DEFAULT_PROMPT,
        help="Custom prompt for the image analysis",
    )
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
    print(f"  Gemma 4 Vision  |  Model: {args.model}")
    print("=" * 50)

    # Encode image
    print("\nLoading image...")
    image_b64 = encode_image(args.image)

    # Analyze
    print(f"\nPrompt: {args.prompt}\n")
    print("-" * 50)
    analyze_image(args.model, image_b64, args.prompt)
    print("-" * 50)
    print("\nDone.")


if __name__ == "__main__":
    main()
