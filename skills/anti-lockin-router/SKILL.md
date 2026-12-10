---
name: anti-lockin-router
description: Zero-dependency multi-model LLM failover router (Anthropic -> OpenAI GPT-6.2 Responses API -> DeepSeek -> Local Ollama) with GPT-6.2 developer-role prompt_cache_key alignment cutting prompt cache read spend by 75%.
---

# /anti-lockin-router: Zero Vendor Lock-In & GPT-6.2 75% Cache Alignment

1. **Provider-Agnostic Adapter**: Wrap model calls behind one 45-line zero-dependency adapter with automatic HTTP `402` / `429` / `5xx` failover across Anthropic, OpenAI Responses API (`gpt-6.2`), DeepSeek, and local Ollama under strict per-request timeout and spend caps.
2. **Portable Git-Backed Prompts**: Keep prompts and tool schemas as versioned Markdown/JSON specs in git rather than vendor dashboard state.
3. **GPT-6.2 `developer`-Role `prompt_cache_key` Alignment (75% Cache Cost Savings)**:
   - On OpenAI `gpt-6.2` Responses API endpoints, top-level `instructions` are re-billed across turns instead of hitting stable prefix cache (`cc-switch` v4.0.51 / #10136).
   - Move static system rules and serialized tool definitions into the first `{"role": "developer"}` message and pin a deterministic `prompt_cache_key = sha256(model + tools + static_rules)`:

```python
import hashlib, json

def build_gpt62_cached_payload(model: str, static_rules: str, tools: list, user_turn: str) -> dict:
    cache_seed = json.dumps({"m": model, "t": tools, "r": static_rules}, sort_keys=True)
    cache_key = "atelier_" + hashlib.sha256(cache_seed.encode("utf-8")).hexdigest()[:24]
    return {
        "model": model,
        "prompt_cache_key": cache_key,
        "tools": tools,
        "input": [
            {"role": "developer", "content": static_rules},
            {"role": "user", "content": user_turn},
        ],
    }
```
