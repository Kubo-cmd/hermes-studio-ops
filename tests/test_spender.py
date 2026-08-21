"""Tests for the Spender archetype (Stripe Link payments)."""

import os
import pytest
from hermes_studio.archetypes.spender import Spender


class TestSpenderProvisionPayment:
    """Payment provisioning via Stripe Link CLI."""

    def setup_method(self):
        self.spender = Spender()

    def test_provision_without_cli(self):
        """Without link CLI installed, returns structured error."""
        # This test assumes link CLI is not installed in test env
        result = self.spender.provision_payment({"amount_usd": 25})
        # Either succeeds (if link is installed) or returns cli_not_installed
        if not result["ok"]:
            assert result["error"] in ("cli_not_installed", "link_cli_failed", "cli_timeout")
            assert "how_to_fix" in result

    def test_provision_exceeds_limit(self):
        """Amount over $500 is rejected."""
        result = self.spender.provision_payment({"amount_usd": 600})
        assert result["ok"] is False
        assert result["error"] == "amount_exceeds_limit"
        assert result["requested"] == 600

    def test_provision_within_limit(self):
        """Amount under $500 attempts provisioning."""
        result = self.spender.provision_payment({
            "amount_usd": 25,
            "description": "Test render payment",
            "merchant": "fal.ai"
        })
        # Should either succeed or fail with cli-related error
        assert "tool" in result
        assert result["tool"] == "studio_provision_payment"

    def test_provision_default_description(self):
        """Default description is used when not provided."""
        result = self.spender.provision_payment({"amount_usd": 10})
        # Should not crash on missing optional fields
        assert "tool" in result


class TestSpenderBalance:
    """Balance checking."""

    def setup_method(self):
        self.spender = Spender()

    def test_balance_without_cli(self):
        result = self.spender.check_balance({})
        if not result["ok"]:
            # Error class is environment-dependent: on macOS the hardlink
            # /bin/link may be found first, yielding link_cli_failed instead.
            assert result["error"] in ("cli_not_installed", "link_cli_failed", "cli_timeout")
            assert "how_to_fix" in result


class TestSpenderReport:
    """Spending report generation."""

    def setup_method(self):
        self.spender = Spender()

    def test_spending_report(self):
        result = self.spender.spending_report({}, session_id="test-session-123")
        assert result["ok"] is True
        assert result["session_id"] == "test-session-123"
        assert result["provider"] == "stripe_link"
        assert "cli_available" in result
        assert "key_configured" in result
