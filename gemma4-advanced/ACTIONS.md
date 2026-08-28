# Gemma 4 Setup & Usage -- Step-by-Step Checklist

## Phase 1: Laptop Setup with Ollama

### Install Ollama
- [ ] Go to [ollama.com](https://ollama.com)
- [ ] Copy the one-liner install command
- [ ] Open a terminal
- [ ] Paste and run the install command
- [ ] Verify installation: `ollama --version`

### Download Gemma 4
- [ ] Decide which model fits your hardware:
  - 24GB+ VRAM (or 32GB+ Mac RAM): `gemma4:31b` (dense, most powerful)
  - 16GB VRAM (or 16GB+ Mac RAM): `gemma4:26b` (MoE, faster)
  - Low-end laptop: `gemma4:e4b` or `gemma4:e2b`
- [ ] Run: `ollama run gemma4:31b` (or your chosen variant)
- [ ] Wait for download (5-15 minutes depending on internet)
- [ ] Start chatting once download completes

### Verify Setup
- [ ] Check model is loaded: `ollama ps`
- [ ] List downloaded models: `ollama list`
- [ ] Test a chat: type a message and verify response
- [ ] Check token speed (~40-50 tokens/sec expected for 31B on Mac)

### Use Ollama Desktop App (Optional)
- [ ] Open Ollama desktop app from system tray / Spotlight
- [ ] Select Gemma 4 model from the model dropdown
- [ ] Use the chat interface instead of terminal

---

## Phase 2: Phone Setup with Google AI Edge Gallery

### Install the App
- [ ] Open App Store (iOS) or Google Play (Android)
- [ ] Search for "Google AI Edge Gallery"
- [ ] Download and install (free, official Google app)
- [ ] Open the app

### Download Gemma 4 Model
- [ ] Tap "AI Chat" in the app
- [ ] IMPORTANT: Select the TOP models (Gemma 4), NOT the bottom ones (Gemma 3)
- [ ] Choose E4B (3.6 GB, recommended) or E2B (2.5 GB, lighter)
- [ ] Wait for model download
- [ ] Tap the blue button to start a chat
- [ ] Wait for "Initializing model" to complete
- [ ] Test with a message

### Phone Tips
- [ ] Keep the app installed for offline/emergency use
- [ ] All data stays on device -- no cloud connection needed
- [ ] Works without internet after initial download
- [ ] Expect ~30 tokens/second on modern phones

---

## Phase 3: Hermes Agent with Local Gemma 4

### Prerequisites
- [ ] Ollama installed and working (Phase 1)
- [ ] Gemma 4 model downloaded

### Start Ollama Server
- [ ] Run: `ollama serve`
- [ ] If you get "address already in use" -- Ollama is already running (that is fine)
- [ ] Verify with: `ollama ps`

### Install Hermes Agent
- [ ] Go to the official Hermes agent GitHub repository
- [ ] Find the curl one-liner install command
- [ ] Open terminal in your desired project folder
- [ ] Paste and run the install command
- [ ] Verify: `hermes version`
- [ ] Update if needed: `hermes update`

### Configure Hermes to Use Local Ollama
- [ ] Run: `hermes model`
- [ ] Scroll down and select "Custom endpoint. Enter URL manually."
- [ ] Enter URL: `localhost:11434/v1`
- [ ] API key: Leave blank / press Enter (no key needed for local)
- [ ] Select your Gemma 4 model from the detected models list
- [ ] Context length: Accept auto-detect
- [ ] Confirm model is saved

### Use Hermes Agent
- [ ] Start the agent: `hermes`
- [ ] Wait for initial model loading (first response is slow)
- [ ] Test with a simple command
- [ ] For coding tasks: open in your project directory
- [ ] Note: Hermes is slower with local models due to system prompt overhead

---

## Phase 4: Alternative -- PiDev Agent (Lighter)

If Hermes is too slow with local models:
- [ ] Research PiDev (the framework OpenClaw is built on)
- [ ] PiDev has minimal tools and minimal prompting
- [ ] Better suited for local models due to less overhead
- [ ] Trade-off: less powerful with cutting-edge cloud models

---

## Phase 5: IDE Integration

### Cursor / VS Code with Ollama
- [ ] Ensure `ollama serve` is running
- [ ] In your IDE, configure the AI provider to use a custom OpenAI-compatible endpoint
- [ ] Set endpoint URL: `http://localhost:11434/v1`
- [ ] Set model name: `gemma4:31b` (or your variant)
- [ ] No API key required
- [ ] Test code completion and chat features

---

## Phase 6: Performance Optimization

### Check Your Specs
- [ ] Paste your system specs into an AI chatbot
- [ ] Ask which Gemma 4 variant is optimal for your hardware
- [ ] For Mac: check unified memory with `system_profiler SPHardwareDataType`
- [ ] For Windows/Linux: check GPU VRAM with `nvidia-smi`

### MLX Optimization (Mac Only)
- [ ] If on Apple Silicon, look into MLX-optimized Gemma 4 models
- [ ] Community MLX support was added within 12 hours of release
- [ ] More efficient inference than standard Ollama on M-series chips

### General Tips
- [ ] Close unnecessary apps to free RAM/VRAM
- [ ] First inference is always slowest (model loading)
- [ ] Subsequent queries are much faster (model stays in memory)
- [ ] Shorter prompts = faster responses
- [ ] MoE models (26B) are faster than dense (31B) at similar quality

---

## Quick Reference Commands

```bash
# Install Ollama (macOS/Linux)
curl -fsSL https://ollama.com/install.sh | sh

# Run Gemma 4 (pick your size)
ollama run gemma4:31b      # Dense, most powerful
ollama run gemma4:26b      # MoE, faster
ollama run gemma4:e4b      # Small, phone-capable
ollama run gemma4:e2b      # Smallest

# Server management
ollama serve               # Start the server
ollama ps                  # Show loaded models
ollama list                # Show downloaded models

# Hermes agent setup
hermes version             # Check version
hermes update              # Update to latest
hermes model               # Configure model provider
hermes                     # Start the agent

# System checks
system_profiler SPHardwareDataType   # Mac hardware info
nvidia-smi                           # Nvidia GPU info
```
