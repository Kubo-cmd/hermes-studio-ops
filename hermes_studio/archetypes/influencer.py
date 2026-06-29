"""Influencer — NVIDIA Nemotron reasoning backend.

Routes creative and reasoning tasks through NVIDIA NIM (Nemotron models).
Falls back gracefully when NVIDIA_API_KEY is not configured.

Integration: NVIDIA NIM API (https://integrate.api.nvidia.com/v1)
Models: nemotron-3-ultra, llama-3.1-nemotron-70b-instruct, etc.
"""

from __future__ import annotations

import json
import logging
import os
from typing import Any

log = logging.getLogger("hermes_studio.influencer")


def _nvidia_base_url() -> str:
    return os.environ.get("NVIDIA_BASE_URL", "https://integrate.api.nvidia.com/v1")


def _default_model() -> str:
    return os.environ.get("NVIDIA_MODEL", "nvidia/llama-3.1-nemotron-70b-instruct")


class Influencer:
    """Reasoning backend powered by NVIDIA Nemotron models.

    Two modes:
    - "route": suggest which model/task pair is optimal (no API call)
    - "infer": actually call NVIDIA NIM for a completion (requires key)
    """

    def routing_advice(self, task_description: str) -> dict:
        """Heuristic routing — no API key needed."""
        task_lower = task_description.lower()

        if any(kw in task_lower for kw in ["image", "video", "3d", "render", "visual", "design"]):
            recommendation = "creative"
            suggested_model = "nvidia/llama-3.1-nemotron-70b-instruct"
            reason = "Creative tasks benefit from Nemotron's instruction-following quality"
        elif any(kw in task_lower for kw in ["plan", "strategy", "analyze", "decide", "compare"]):
            recommendation = "reasoning"
            suggested_model = _default_model()
            reason = "Analytical tasks routed through NVIDIA's Nemotron reasoning model"
        elif any(kw in task_lower for kw in ["code", "debug", "refactor", "build", "implement"]):
            recommendation = "code"
            suggested_model = "nvidia/llama-3.1-nemotron-70b-instruct"
            reason = "Code generation routed through NVIDIA NIM"
        else:
            recommendation = "general"
            suggested_model = _default_model()
            reason = "General-purpose inference via NVIDIA NIM"

        return {
            "ok": True,
            "archetype": "Influencer",
            "recommendation": recommendation,
            "suggested_model": suggested_model,
            "backend": "nvidia_nim",
            "endpoint": _nvidia_base_url(),
            "key_configured": bool(os.environ.get("NVIDIA_API_KEY")),
            "reason": reason,
        }

    def infer(self, args: dict, **kwargs) -> dict:
        """Call NVIDIA NIM for a completion. Requires NVIDIA_API_KEY."""
        if not os.environ.get("NVIDIA_API_KEY"):
            return {
                "ok": False,
                "tool": "studio_nvidia_infer",
                "error": "backend_not_configured",
                "missing_env": "NVIDIA_API_KEY",
                "how_to_fix": (
                    "Set NVIDIA_API_KEY in ~/.hermes/.env. "
                    "Get a key from https://build.nvidia.com/ "
                    "Then run: hermes doctor"
                ),
            }

        prompt = args.get("prompt", "")
        model = args.get("model", _default_model())
        max_tokens = args.get("max_tokens", 2048)
        temperature = args.get("temperature", 0.7)

        try:
            import urllib.request

            payload = json.dumps({
                "model": model,
                "messages": [{"role": "user", "content": prompt}],
                "max_tokens": max_tokens,
                "temperature": temperature,
            }).encode()

            req = urllib.request.Request(
                f"{_nvidia_base_url()}/chat/completions",
                data=payload,
                headers={
                    "Authorization": f"Bearer {os.environ['NVIDIA_API_KEY']}",
                    "Content-Type": "application/json",
                },
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=60) as resp:
                result = json.loads(resp.read())

            content = result["choices"][0]["message"]["content"]
            usage = result.get("usage", {})

            return {
                "ok": True,
                "tool": "studio_nvidia_infer",
                "model": model,
                "backend": "nvidia_nim",
                "content": content,
                "tokens_used": usage.get("total_tokens"),
                "provider": "nvidia",
            }
        except Exception as e:
            log.warning("NVIDIA inference failed: %s", e)
            return {
                "ok": False,
                "tool": "studio_nvidia_infer",
                "error": "nvidia_call_failed",
                "detail": str(e),
                "model": model,
                "how_to_fix": "Check NVIDIA_API_KEY and model name. Verify https://integrate.api.nvidia.com/v1 is accessible.",
            }
