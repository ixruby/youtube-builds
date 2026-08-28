# Knowledge: Running AI Models Locally

Key learnings from researching and setting up local AI with Google Gemma 4.

## Why Run AI Locally?

### Privacy
- Your prompts, documents, and images never leave your machine
- No corporate entity stores or trains on your data
- Critical for sensitive work: legal docs, medical records, proprietary code, personal photos
- Meets compliance requirements (HIPAA, GDPR) without extra infrastructure

### Cost
- Zero ongoing API costs -- the model runs on hardware you already own
- No rate limits, no throttling, no surprise bills
- One-time download, unlimited usage forever

### Speed and Availability
- No network latency -- responses start instantly
- Works offline (airplane, remote locations, internet outages)
- No server downtime or capacity issues
- Consistent performance regardless of how many other users exist

### Control
- Pick the exact model version and quantization
- Customize system prompts without restrictions
- No content filtering unless you add it yourself
- Integrate into any local workflow or pipeline

## Model Selection Guide

### How to Choose the Right Size

**E2B (2B)** -- Use when:
- Running on a phone, Raspberry Pi, or very old laptop
- You need fast responses and the task is simple (classification, extraction, short Q&A)
- Memory is extremely constrained

**E4B (4B)** -- Use when:
- You have a regular laptop or desktop with 8+ GB RAM
- Tasks include summarization, code assistance, general chat
- You want a good balance of speed and quality
- This is the best starting point for most people

**26B** -- Use when:
- You have a GPU with 16+ GB VRAM (RTX 3090/4080/4090, M2 Pro+)
- You need higher quality reasoning, creative writing, or complex analysis
- You are doing image/vision analysis and want better accuracy
- Quality matters more than speed

**31B** -- Use when:
- You have top-tier hardware (24+ GB VRAM, 64+ GB RAM)
- You need the best possible output quality
- You are doing research or production-grade work
- You can tolerate slower generation speeds

### Quantization Matters

Models come in different quantization levels (how compressed the weights are):
- **Q8** -- Highest quality, largest file, most RAM needed
- **Q6_K** -- Near-original quality, good compression
- **Q4_K_M** -- Best balance of quality and size (recommended default)
- **Q4_K_S** -- Slightly smaller than Q4_K_M
- **Q3** and below -- Noticeable quality loss, only for very constrained hardware

Rule of thumb: Always start with Q4_K_M. Only go lower if it does not fit in your memory.

## Ollama vs LM Studio vs Google AI Studio

| Feature | Ollama | LM Studio | Google AI Studio |
|---------|--------|-----------|-----------------|
| Interface | CLI + API | Desktop GUI | Web browser |
| Ease of use | Medium | Easy | Easiest |
| Privacy | Full local | Full local | Cloud (Google servers) |
| API access | Yes (port 11434) | Yes (OpenAI-compatible) | Yes (Gemini API) |
| Offline | Yes | Yes | No |
| Custom models | Yes (Modelfile) | Yes (GGUF import) | No |
| Best for | Developers, automation | Non-technical users, testing | Quick experiments |

**Verdict:** Use Ollama for scripting and automation. Use LM Studio if you want a visual chat interface. Use Google AI Studio only for quick tests before committing to local.

## Multimodal Capabilities

Gemma 4 handles more than text:

### Vision (Images)
- Describe what is in a photo
- Read text from screenshots (OCR)
- Analyze charts, diagrams, and documents
- Compare multiple images
- Works with PNG, JPG, WebP

### Audio
- Transcribe spoken audio
- Summarize audio content
- Answer questions about audio clips
- Works with common audio formats

### Text
- Standard chat and Q&A
- Code generation and review
- Summarization and translation
- Creative writing
- Structured data extraction

## Practical Tips

1. **Start small, scale up.** Pull the 4B model first. Only upgrade if quality is not sufficient.
2. **Keep Ollama running as a service.** It serves the API on port 11434 automatically.
3. **Use the API, not just the CLI.** Build scripts that call `localhost:11434` for automation.
4. **Monitor VRAM usage.** If your GPU runs out of memory, Ollama falls back to CPU (much slower).
5. **Quantized models are fine.** Q4_K_M is nearly as good as full precision for most tasks.
6. **Batch your requests.** Local models have no rate limits -- process entire folders of files.
7. **Combine with other tools.** Pipe output into jq, rg, or other CLI tools for powerful workflows.

## What Local AI Cannot Do (Yet)

- Real-time web search (the model has a knowledge cutoff)
- Match the largest cloud models (GPT-4o, Claude Opus) on the hardest reasoning tasks
- Run the biggest models (70B+) without enterprise hardware
- Auto-update its knowledge without re-downloading
