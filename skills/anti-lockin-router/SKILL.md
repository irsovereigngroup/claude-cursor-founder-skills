---
name: anti-lockin-router
description: Zero-dependency multi-model LLM fallback pattern (Anthropic -> OpenAI -> DeepSeek -> Local Ollama) so no single API rate-limit, price hike, or platform rug-pull takes your app offline.
---
# /anti-lockin-router — Zero Vendor Lock-In Model Router
1. Never hardcode a single proprietary SDK inside business logic; wrap completions behind one 40-line provider-agnostic adapter.
2. Configure automatic HTTP 402/429/5xx failover across 3 independent providers with strict per-request timeout and spend caps.
3. Store prompts as portable Markdown/JSON specs in git, never trapped inside a vendor dashboard.
