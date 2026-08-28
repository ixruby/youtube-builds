# Actions: Gemma 4 Local Setup Checklist

## Phase 1: Install Runtime

- [ ] **Install Ollama**
  - Windows: Download installer from https://ollama.com/download
  - macOS: `brew install ollama`
  - Linux: `curl -fsSL https://ollama.com/install.sh | sh`
- [ ] **Verify Ollama is running**
  - Run `ollama --version` in terminal
  - Check that `http://localhost:11434` responds
- [ ] **Optional: Install LM Studio** for a GUI interface
  - Download from https://lmstudio.ai

## Phase 2: Download Model

- [ ] **Pull the E4B model** (recommended starting point)
  - `ollama pull gemma4:4b`
  - Wait for download (~2.5 GB)
- [ ] **Test the model works**
  - `ollama run gemma4:4b "Say hello in 3 languages"`
  - Confirm you get a coherent response
- [ ] **Optional: Pull larger model** if hardware supports it
  - `ollama pull gemma4:26b` (needs 16+ GB VRAM)

## Phase 3: Run Scripts

- [ ] **Install Python dependencies**
  - `pip install requests Pillow` (or `uv pip install requests Pillow`)
- [ ] **Run the setup script**
  - `bash scripts/setup-gemma.sh`
  - Confirm it reports success
- [ ] **Test interactive chat**
  - `python scripts/gemma-chat.py`
  - Have a short conversation, verify quality
- [ ] **Test vision capabilities**
  - Find any image file (screenshot, photo, diagram)
  - `python scripts/gemma-vision.py path/to/image.jpg`
  - Confirm it describes the image accurately

## Phase 4: Integrate Into Workflow

- [ ] **Keep Ollama running as a background service**
  - It auto-starts on macOS/Linux after install
  - On Windows, Ollama runs as a system tray app
- [ ] **Set up aliases** for quick access
  - `alias chat="python ~/Projects/youtube-builds/gemma4-local/scripts/gemma-chat.py"`
  - `alias vision="python ~/Projects/youtube-builds/gemma4-local/scripts/gemma-vision.py"`
- [ ] **Test API integration** from other projects
  - Any HTTP client can POST to `http://localhost:11434/api/generate`
  - Compatible with OpenAI client libraries using Ollama's OpenAI-compatible endpoint

## Phase 5: Optional Upgrades

- [ ] **Try different model sizes** and compare quality
  - `ollama pull gemma4:2b` (fastest, lowest quality)
  - `ollama pull gemma4:26b` (high quality, needs GPU)
  - `ollama pull gemma4:31b` (maximum quality)
- [ ] **Explore multimodal** -- test with different image types
  - Screenshots, charts, handwritten notes, photos
- [ ] **Build a local RAG pipeline** -- combine Gemma with a vector database for document Q&A
- [ ] **Set up a web UI** -- tools like Open WebUI provide a ChatGPT-like frontend for Ollama

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `ollama: command not found` | Reinstall Ollama, ensure it is in PATH |
| Model download stuck | Check internet, retry with `ollama pull` |
| Slow responses | Use a smaller model (4b instead of 26b) or check GPU is being used |
| Out of memory | Close other apps, use a smaller/more quantized model |
| API not responding | Run `ollama serve` manually, check port 11434 is not blocked |
| Vision not working | Ensure model supports vision (gemma4 does natively) |
