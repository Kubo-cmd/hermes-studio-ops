"""Tests for the Influencer archetype (NVIDIA Nemotron backend)."""

import os
import pytest
from hermes_studio.archetypes.influencer import Influencer


class TestInfluencerRouting:
    """Routing advice works without an API key."""

    def setup_method(self):
        self.influencer = Influencer()

    def test_creative_task_routing(self):
        result = self.influencer.routing_advice("Generate a cyberpunk city image")
        assert result["ok"] is True
        assert result["recommendation"] == "creative"
        assert "nemotron" in result["suggested_model"].lower() or "nvidia" in result["suggested_model"].lower()
        assert result["backend"] == "nvidia_nim"

    def test_reasoning_task_routing(self):
        result = self.influencer.routing_advice("Analyze the best L2 for airdrop farming")
        assert result["ok"] is True
        assert result["recommendation"] == "reasoning"

    def test_code_task_routing(self):
        result = self.influencer.routing_advice("Build a FastAPI websocket server")
        assert result["ok"] is True
        assert result["recommendation"] == "code"

    def test_general_task_routing(self):
        result = self.influencer.routing_advice("Tell me about the weather")
        assert result["ok"] is True
        assert result["recommendation"] == "general"

    def test_key_configured_flag(self):
        result = self.influencer.routing_advice("test task")
        # No key in test environment
        assert result["key_configured"] is False

    def test_key_configured_flag_true(self):
        os.environ["NVIDIA_API_KEY"] = "test-key-123"
        try:
            result = self.influencer.routing_advice("test task")
            assert result["key_configured"] is True
        finally:
            del os.environ["NVIDIA_API_KEY"]


class TestInfluencerInfer:
    """Inference requires API key."""

    def setup_method(self):
        self.influencer = Influencer()

    def test_infer_without_key(self):
        # Ensure no key
        os.environ.pop("NVIDIA_API_KEY", None)
        result = self.influencer.infer({"prompt": "Hello world"})
        assert result["ok"] is False
        assert result["error"] == "backend_not_configured"
        assert "NVIDIA_API_KEY" in result["missing_env"]
        assert "how_to_fix" in result

    def test_infer_with_key_mock(self):
        """With a key set, the infer call attempts the API (will fail on network but validates the path)."""
        os.environ["NVIDIA_API_KEY"] = "fake-key-for-test"
        result = self.influencer.infer({"prompt": "test"})
        # Will fail because the key is fake, but should NOT be "backend_not_configured"
        assert result.get("error") != "backend_not_configured"
        # Should either succeed (unlikely) or fail with nvidia_call_failed
        assert "tool" in result
        assert result["tool"] == "studio_nvidia_infer"
        del os.environ["NVIDIA_API_KEY"]
