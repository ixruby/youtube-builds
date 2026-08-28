# Run Google Gemma 4 Locally

Run Google's Gemma 4 model locally on your own machine. Fully private, fully free, no API keys needed.

## What is Gemma 4?

Gemma 4 is Google's open-weight multimodal AI model family. It handles **text, images, and audio** and runs entirely on your hardware -- your data never leaves your machine.

Key highlights:
- **Free and open-weight** -- no subscription, no API costs
- **Multimodal** -- processes text, images, and audio inputs
- **Private** -- runs 100% locally, no data sent to any server
- **Multiple sizes** -- pick the model that fits your hardware

## Model Sizes

| Model | Parameters | VRAM Required | Best For |
|-------|-----------|---------------|----------|
| **Gemma 4 E2B** | ~2 billion | ~2 GB | Ultra-lightweight, mobile/edge devices |
| **Gemma 4 E4B** | ~4 billion | ~4 GB | Light tasks, laptops, quick responses |
| **Gemma 4 26B** | ~26 billion | ~16 GB | Strong general-purpose, good quality |
| **Gemma 4 31B** | ~31 billion | ~20 GB | Maximum quality, research-grade output |

**Recommendation:** Start with **E4B** (4 billion) if you have 8+ GB RAM. Move to **26B** if you have a GPU with 16+ GB VRAM and want better quality.

## System Requirements

### Minimum (E2B / E4B models)
- 8 GB RAM
- Any modern CPU (Apple Silicon, Intel 10th gen+, AMD Zen 2+)
- 5 GB free disk space

### Recommended (26B / 31B models)
- 32 GB RAM or 16+ GB VRAM GPU
- NVIDIA GPU (RTX 3090, 4080, 4090) or Apple Silicon M2 Pro+
- 25 GB free disk space

## Three Ways to Run Gemma 4 Locally

### 1. Ollama (Recommended -- Easiest)

Ollama is a CLI tool that downloads and runs models in one command.

```bash
# Install Ollama
# Windows: Download from https://ollama.com/download
# macOS: brew install ollama
# Linux: curl -fsSL https://ollama.com/install.sh | sh

# Pull and run Gemma 4 (4B variant)
ollama pull gemma4:4b
ollama run gemma4:4b

# Or try the larger 26B model
ollama pull gemma4:26b
ollama run gemma4:26b
```

Ollama also exposes a local API at `http://localhost:11434` that you can integrate into any app.

### 2. LM Studio (Best GUI)

LM Studio provides a desktop app with a ChatGPT-like interface.

1. Download from [https://lmstudio.ai](https://lmstudio.ai)
2. Search for "Gemma 4" in the model browser
3. Download the quantized version that fits your hardware (Q4_K_M recommended)
4. Click "Load" and start chatting

LM Studio also runs a local OpenAI-compatible API server.

### 3. Google AI Studio (Cloud, Free Tier)

If you want to test before running locally:

1. Go to [https://aistudio.google.com](https://aistudio.google.com)
2. Select Gemma 4 from the model list
3. Use the chat interface -- free tier available
4. Export prompts/configs when ready to run locally

## Quick Start with This Repo

```bash
# 1. Run the setup script (installs Ollama + pulls model)
bash scripts/setup-gemma.sh

# 2. Interactive chat
python scripts/gemma-chat.py

# 3. Analyze an image
python scripts/gemma-vision.py path/to/image.jpg
```

## Privacy Benefits

- **Zero data transmission** -- your prompts and files stay on your machine
- **No account required** -- no sign-up, no tracking, no telemetry
- **Offline capable** -- works without internet after initial model download
- **Full control** -- you own the model weights, run it how you want

## Links

- [Ollama](https://ollama.com)
- [LM Studio](https://lmstudio.ai)
- [Google AI Studio](https://aistudio.google.com)
- [Gemma on Hugging Face](https://huggingface.co/google/gemma-4)
- [Gemma Documentation](https://ai.google.dev/gemma)
