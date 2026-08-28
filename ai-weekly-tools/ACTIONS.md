# Actionable Setup Checklist

Step-by-step instructions for trying each tool mentioned in the roundup.

---

## 1. Claude's Emotions Research

- [ ] Read the Anthropic research paper on Claude's functional emotional states
- [ ] Experiment with prompt framing: compare adversarial prompts vs collaborative prompts on the same task
- [ ] Measure output quality differences (use a rubric: accuracy, completeness, tone, helpfulness)
- [ ] Apply findings: rewrite your most-used prompts to use collaborative framing
- [ ] Link: https://www.anthropic.com/research

---

## 2. Claude Code Autonomous Testing

- [ ] Ensure Claude Code is installed: `npm install -g @anthropic-ai/claude-code` (or update to latest)
- [ ] Open a project with existing tests
- [ ] Run: `claude "write and run tests for all untested functions in src/"`
- [ ] Let it iterate autonomously -- it will write tests, run them, debug failures, and re-run
- [ ] Review the generated test files for quality and coverage
- [ ] For full autonomous mode, use `claude --dangerously-skip-permissions` (use with caution)
- [ ] Set up a CI integration: have Claude Code run in your GitHub Actions to auto-fix failing tests

---

## 3. OpenAI Super App

- [ ] Update ChatGPT app to latest version (iOS/Android)
- [ ] Explore the unified interface: chat, image gen, search, voice all in one place
- [ ] Try native image generation within chat (no separate DALL-E needed)
- [ ] Test the integrated search feature for real-time information
- [ ] Compare against your current multi-tool workflow -- is consolidation worth it?
- [ ] Link: https://chat.openai.com

---

## 4. Microsoft Council (Multi-Model Fact-Checking)

- [ ] Install Ollama locally: https://ollama.ai
- [ ] Pull at least 2 models: `ollama pull llama3` and `ollama pull mistral`
- [ ] Optionally pull a third: `ollama pull gemma2`
- [ ] See `tools/council-checker.md` for a Claude Code skill that automates this
- [ ] Practice: run a factual claim through all models and compare
- [ ] Build the habit: for any critical AI output, cross-reference with a second model
- [ ] For enterprise: explore Microsoft's official Council API when available

---

## 5. Gemini Agent Mode

- [ ] Open Google AI Studio: https://aistudio.google.com
- [ ] Or use Gemini directly: https://gemini.google.com
- [ ] Enable agent mode (look for "Agent" or "Actions" toggle)
- [ ] Test with Google Workspace tasks:
  - "Schedule a meeting with X next Tuesday at 2pm"
  - "Create a Google Doc summarizing my last 5 emails about project Y"
  - "Add these items to my Google Sheet"
- [ ] Test multi-step chains: "Find flights to NYC, compare prices, and add the cheapest to my calendar"
- [ ] Compare reliability to manual execution -- note where it succeeds and fails

---

## 6. Google VO3.1 Free Video Generation

- [ ] Open Google AI Studio: https://aistudio.google.com
- [ ] Navigate to the video generation section (VO3.1 / Veo 3.1)
- [ ] See `tools/video-generator.md` for detailed prompting guide
- [ ] Start with simple prompts: "A cat walking through a garden, cinematic lighting"
- [ ] Experiment with style modifiers: "in the style of Wes Anderson", "noir aesthetic"
- [ ] Test for business use: product demos, social media content, presentations
- [ ] Download and evaluate quality vs paid alternatives (Runway, Pika, Sora)
- [ ] Note: free tier has generation limits -- check current quotas

---

## 7. Z.AI Design-to-Code

- [ ] Visit Z.AI (check latest URL -- the tool may be at z.ai or a subdomain)
- [ ] Upload a screenshot of any design (Figma export, website screenshot, mockup)
- [ ] Review the generated HTML/CSS/JS output
- [ ] Compare against the original design -- check the 94.8% accuracy claim yourself
- [ ] See `tools/design-to-code.md` for a Claude Code skill that does similar work
- [ ] Integrate into your workflow: screenshot designs, generate code, refine manually
- [ ] Test edge cases: complex layouts, responsive design, animations

---

## 8. Perplexity Tax Filing

- [ ] Visit https://perplexity.ai
- [ ] Look for the tax filing feature (may be US-only, seasonal)
- [ ] Test with a simple tax scenario (do NOT submit real returns without verification)
- [ ] Compare its suggestions against TurboTax or a CPA
- [ ] Evaluate: is AI tax filing accurate enough for your situation?
- [ ] Key concern: verify all deduction suggestions independently
- [ ] Note: this is a signal of AI entering regulated industries, not necessarily a recommendation to use it for actual filing yet

---

## 9. Google AI Edge Gallery (Offline AI on Phone)

- [ ] Install from Google Play Store: search "AI Edge Gallery"
- [ ] (Already installed on Vishnu's S25 Ultra)
- [ ] See `tools/offline-ai-setup.md` for complete setup with all 4 use cases
- [ ] Download at least one model for offline use (do this on Wi-Fi -- models are large)
- [ ] Test all four capabilities:
  - Image analysis: point camera at something, get description
  - Offline chat: have a conversation with no internet
  - Voice transcription: record speech, get text
  - Agent skills: try multi-step on-device tasks
- [ ] Test in airplane mode to verify true offline operation
- [ ] Compare speed and quality vs cloud-based equivalents

---

## Priority Order (What to Try First)

If you only have 30 minutes:
1. **Claude Code autonomous testing** -- immediate productivity impact
2. **Google AI Edge Gallery** -- already on your phone, try offline chat
3. **VO3.1 video generation** -- free, fun, and useful for content

If you have a full afternoon:
4. **Council checker with Ollama** -- set up multi-model verification
5. **Gemini agent mode** -- test Google Workspace automation
6. **Z.AI / design-to-code** -- speed up your design implementation workflow

For research and awareness:
7. **Claude emotions research** -- read the paper, improve your prompts
8. **OpenAI super app** -- evaluate the consolidated experience
9. **Perplexity tax filing** -- interesting signal, low urgency
