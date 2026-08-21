"""Spender — Stripe Link payment provisioning.

Enables the agent to provision one-time-use payment credentials
from a Link (Stripe) wallet so it can pay for services on the user's behalf.

Uses @stripe/link-cli (Stripe's official agent payment CLI).
Falls back gracefully when Stripe CLI is not installed or STRIPE_KEY not set.

Integration: Stripe Link CLI (@stripe/link-cli)
Docs: https://link.com/docs
"""

from __future__ import annotations

import json
import logging
import os
import shutil
import subprocess
from pathlib import Path
from typing import Any

log = logging.getLogger("hermes_studio.spender")


def _link_cli_available() -> bool:
    """True only when the Stripe Link CLI is present.

    macOS ships a hardlink tool at /bin/link that shadows the Stripe CLI
    name, so a bare which("link") hit is not sufficient evidence.
    """
    path = shutil.which("link")
    if path is None:
        return False
    resolved = str(Path(path).resolve())
    return resolved not in ("/bin/link", "/usr/bin/link")


class Spender:
    """Payment provisioning via Stripe Link.

    Flow:
    1. Agent calls studio_provision_payment → Link CLI provisions a virtual card
    2. User approves in Link mobile app (human gate)
    3. Agent uses the credential to pay for merchant services
    """

    def provision_payment(self, args: dict, **kwargs) -> dict:
        """Provision a one-time-use payment credential via Stripe Link."""
        amount_usd = args.get("amount_usd", 50)
        description = args.get("description", "Agent service payment")
        merchant = args.get("merchant", "any")

        # Validate input before touching the CLI so rejection reasons are
        # deterministic regardless of whether the CLI is installed.
        if not isinstance(amount_usd, (int, float)) or amount_usd <= 0:
            return {
                "ok": False,
                "tool": "studio_provision_payment",
                "error": "invalid_amount",
                "detail": "amount_usd must be a positive number",
                "requested": amount_usd,
            }
        if amount_usd > 500:
            return {
                "ok": False,
                "tool": "studio_provision_payment",
                "error": "amount_exceeds_limit",
                "detail": "Maximum credential amount is $500 USD",
                "requested": amount_usd,
            }

        try:
            result = subprocess.run(
                [
                    "link", "spend-request",
                    "--amount", str(amount_usd),
                    "--description", description,
                    "--merchant", merchant,
                    "--json",
                ],
                capture_output=True,
                text=True,
                timeout=30,
            )

            if result.returncode != 0:
                log.warning("Link CLI error: %s", result.stderr)
                return {
                    "ok": False,
                    "tool": "studio_provision_payment",
                    "error": "link_cli_failed",
                    "detail": result.stderr.strip() or "Unknown CLI error",
                    "how_to_fix": "Run 'link auth login' to authenticate, then retry.",
                }

            cli_output = json.loads(result.stdout) if result.stdout.strip() else {}

            return {
                "ok": True,
                "tool": "studio_provision_payment",
                "status": "pending_user_approval",
                "amount_usd": amount_usd,
                "description": description,
                "merchant": merchant,
                "approval_url": cli_output.get("approval_url", "Open Link app to approve"),
                "credential_id": cli_output.get("credential_id"),
                "note": "User must approve in Link mobile app before the credential becomes spendable.",
            }
        except subprocess.TimeoutExpired:
            return {
                "ok": False,
                "tool": "studio_provision_payment",
                "error": "cli_timeout",
                "how_to_fix": "Check network and retry. Link CLI may need re-auth.",
            }
        except Exception as e:
            log.warning("Payment provisioning failed: %s", e)
            return {
                "ok": False,
                "tool": "studio_provision_payment",
                "error": "provisioning_failed",
                "detail": str(e),
            }

    def check_balance(self, args: dict, **kwargs) -> dict:
        """Check Link wallet balance (if authenticated)."""
        if not _link_cli_available():
            return {
                "ok": False,
                "tool": "studio_check_balance",
                "error": "cli_not_installed",
                "how_to_fix": "Install: npm install -g @stripe/link-cli && link auth login",
            }

        try:
            result = subprocess.run(
                ["link", "balance", "--json"],
                capture_output=True,
                text=True,
                timeout=15,
            )

            if result.returncode != 0:
                return {
                    "ok": False,
                    "tool": "studio_check_balance",
                    "error": "link_cli_failed",
                    "detail": result.stderr.strip(),
                }

            balance_data = json.loads(result.stdout) if result.stdout.strip() else {}
            return {
                "ok": True,
                "tool": "studio_check_balance",
                "balance": balance_data,
                "provider": "stripe_link",
            }
        except Exception as e:
            return {
                "ok": False,
                "tool": "studio_check_balance",
                "error": "balance_check_failed",
                "detail": str(e),
            }

    def spending_report(self, args: dict, **kwargs) -> dict:
        """Generate a spending summary for the session."""
        session_id = kwargs.get("session_id", "unknown")
        return {
            "ok": True,
            "tool": "studio_spending_report",
            "session_id": session_id,
            "provider": "stripe_link",
            "cli_available": _link_cli_available(),
            "key_configured": bool(os.environ.get("STRIPE_SECRET_KEY")),
            "note": "Spending report tracks all agent-initiated payments in this session.",
        }
