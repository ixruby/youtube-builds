# Council Checker -- Multi-Model Comparison Skill

Inspired by Microsoft Council's dual-model fact-checking approach. This Claude Code skill runs the same prompt through multiple local AI models via Ollama and compares their responses, highlighting where they agree and disagree.

---

## Prerequisites

1. **Ollama installed**: https://ollama.ai
2. **At least 2 models pulled**:
   ```bash
   ollama pull llama3
   ollama pull mistral
   ollama pull gemma2        # optional third model
   ollama pull phi3           # optional fourth model
   ```
3. **Ollama running**: `ollama serve` (or it auto-starts on install)

---

## The Skill

### Claude Code Slash Command: `/council`

Add this as a Claude Code skill. When invoked, it:
1. Takes a prompt from the user
2. Sends it to all available Ollama models
3. Collects responses
4. Analyzes agreements and disagreements
5. Produces a verdict report

### Implementation Script

Save as `council_checker.py` and run with: `python council_checker.py "Your question here"`

```python
#!/usr/bin/env python3
"""
Council Checker -- Multi-Model Fact Verification
Inspired by Microsoft Council's dual-model approach.

Runs the same prompt through multiple Ollama models and compares outputs.
"""

import subprocess
import json
import sys
import time
from typing import Optional


# Models to query -- add/remove based on what you have pulled
MODELS = [
    "llama3",
    "mistral",
    "gemma2",
    # "phi3",
    # "qwen2",
]


def query_ollama(model: str, prompt: str, timeout: int = 120) -> Optional[str]:
    """Send a prompt to an Ollama model and return the response."""
    try:
        result = subprocess.run(
            ["ollama", "run", model, prompt],
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        if result.returncode == 0:
            return result.stdout.strip()
        else:
            return f"[ERROR] {model} failed: {result.stderr.strip()}"
    except subprocess.TimeoutExpired:
        return f"[TIMEOUT] {model} did not respond within {timeout}s"
    except FileNotFoundError:
        return "[ERROR] Ollama not found. Install from https://ollama.ai"


def get_available_models() -> list[str]:
    """Check which models are actually available locally."""
    try:
        result = subprocess.run(
            ["ollama", "list"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        if result.returncode == 0:
            lines = result.stdout.strip().split("\n")[1:]  # skip header
            available = []
            for line in lines:
                if line.strip():
                    model_name = line.split()[0].split(":")[0]
                    available.append(model_name)
            return available
        return []
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return []


def run_council(prompt: str) -> str:
    """Run the prompt through all available models and generate a comparison report."""
    available = get_available_models()
    if not available:
        return "No Ollama models found. Run: ollama pull llama3 && ollama pull mistral"

    models_to_use = [m for m in MODELS if m in available]
    if len(models_to_use) < 2:
        # Fall back to whatever is available
        models_to_use = available[:4]

    if len(models_to_use) < 2:
        return "Need at least 2 models for council. Pull more models with: ollama pull <model>"

    print(f"\n{'='*60}")
    print(f"COUNCIL CHECKER -- Multi-Model Verification")
    print(f"{'='*60}")
    print(f"Prompt: {prompt}")
    print(f"Models: {', '.join(models_to_use)}")
    print(f"{'='*60}\n")

    responses = {}
    for model in models_to_use:
        print(f"Querying {model}...")
        start = time.time()
        response = query_ollama(model, prompt)
        elapsed = time.time() - start
        responses[model] = response
        print(f"  Done ({elapsed:.1f}s)\n")

    # Build the report
    report = []
    report.append(f"# Council Report")
    report.append(f"")
    report.append(f"**Prompt:** {prompt}")
    report.append(f"**Models queried:** {', '.join(models_to_use)}")
    report.append(f"**Timestamp:** {time.strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"")

    report.append(f"---")
    report.append(f"")
    report.append(f"## Individual Responses")
    report.append(f"")

    for model, response in responses.items():
        report.append(f"### {model}")
        report.append(f"")
        report.append(response or "(no response)")
        report.append(f"")

    report.append(f"---")
    report.append(f"")
    report.append(f"## Analysis")
    report.append(f"")

    # Simple agreement analysis based on response length and key terms
    all_responses = [r for r in responses.values() if r and not r.startswith("[")]
    if len(all_responses) >= 2:
        # Extract common words (very basic -- Claude can do deeper analysis)
        word_sets = []
        for r in all_responses:
            words = set(r.lower().split())
            word_sets.append(words)

        if len(word_sets) >= 2:
            common = word_sets[0]
            for ws in word_sets[1:]:
                common = common & ws

            unique_per_model = {}
            for i, (model, _) in enumerate(
                [(m, r) for m, r in responses.items() if r and not r.startswith("[")]
            ):
                if i < len(word_sets):
                    others = set()
                    for j, ws in enumerate(word_sets):
                        if j != i:
                            others |= ws
                    unique_per_model[model] = word_sets[i] - others

            report.append(f"**Agreement level:** {len(common)} shared terms across all models")
            report.append(f"")

            if unique_per_model:
                report.append(f"**Unique terms per model** (potential disagreement signals):")
                for model, unique in unique_per_model.items():
                    # Filter to meaningful words (longer than 4 chars)
                    meaningful = sorted([w for w in unique if len(w) > 4])[:10]
                    if meaningful:
                        report.append(f"- **{model}:** {', '.join(meaningful)}")
                report.append(f"")

        report.append(f"**Recommendation:** Review responses above for factual claims. ")
        report.append(f"Where models agree, confidence is higher. ")
        report.append(f"Where they disagree, verify independently.")
    else:
        report.append(f"Not enough valid responses for comparison.")

    report.append(f"")
    report.append(f"---")
    report.append(f"*Generated by Council Checker*")

    output = "\n".join(report)
    print(output)
    return output


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python council_checker.py \"Your question or claim to verify\"")
        print("")
        print("Examples:")
        print('  python council_checker.py "What is the capital of Australia?"')
        print('  python council_checker.py "Is it true that glass is a liquid?"')
        print('  python council_checker.py "Explain the difference between TCP and UDP"')
        sys.exit(1)

    prompt = " ".join(sys.argv[1:])
    run_council(prompt)
```

---

## Usage in Claude Code

When working in Claude Code, you can use this pattern manually:

```
Run the following through council verification:
"What causes aurora borealis?"
```

Claude Code will:
1. Run `python council_checker.py "What causes aurora borealis?"`
2. Show you all model responses
3. Highlight agreements and disagreements

---

## Use Cases

| Scenario | Why Council Helps |
|----------|-------------------|
| Factual claims | Different models have different training data cutoffs and biases |
| Code review | One model may catch bugs another misses |
| Medical/legal info | Cross-referencing reduces hallucination risk |
| Historical facts | Models disagree on edge cases -- disagreement is a signal to verify |
| Technical explanations | Multiple perspectives reveal nuance |

---

## Advanced: Weighted Council

For more sophisticated usage, weight models by their known strengths:
- **llama3** -- strong general knowledge, good reasoning
- **mistral** -- good at structured tasks, coding
- **gemma2** -- balanced, good at following instructions
- **phi3** -- compact but capable, fast responses

When models with known strengths in a domain agree, that carries more weight than agreement between models that are all weak in that area.

---

## Limitations

- Ollama models are smaller than cloud models -- they will have more errors individually
- Basic word overlap analysis is crude -- for deeper analysis, have Claude interpret the responses
- Slow on CPU-only machines -- GPU recommended for multiple model queries
- Models may parrot similar training data rather than providing truly independent verification
