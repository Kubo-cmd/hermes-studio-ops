"""Operator — orchestrates earn/spend/run workflows.

Ties together the full agentic commerce loop:
- Plan (Architect) → Create (Creator) → Reason (Influencer) → Pay (Spender) → Observe (Visualizer)

This is the archetype that makes hermes-studio-ops a complete
"agent that earns, spends, and runs real operations" entry for the
NVIDIA x Stripe x Nous Research Business Hackathon.
"""

from __future__ import annotations

import json
import logging
import os
import uuid
from datetime import datetime, timezone
from typing import Any

log = logging.getLogger("hermes_studio.operator")


class Operator:
    """End-to-end workflow orchestrator.

    The Operator doesn't replace the Hermes agent loop — it sits alongside
    it as a tool the agent can call to run multi-step business workflows
    that span planning, creation, payment, and observation.
    """

    def run_workflow(self, args: dict, **kwargs) -> dict:
        """Execute a named workflow with the given parameters."""
        workflow = args.get("workflow", "unknown")
        params = args.get("params", {})
        session_id = kwargs.get("session_id", "default")

        workflow_id = f"wf_{uuid.uuid4().hex[:12]}"
        started_at = datetime.now(timezone.utc).isoformat()

        # Dispatch to the right workflow handler
        handlers = {
            "create_and_monetize": self._create_and_monetize,
            "provision_and_render": self._provision_and_render,
            "full_automation": self._full_automation,
        }

        handler = handlers.get(workflow)
        if not handler:
            return {
                "ok": False,
                "tool": "studio_run_workflow",
                "error": "unknown_workflow",
                "available_workflows": list(handlers.keys()),
                "requested": workflow,
            }

        result = handler(params, session_id=session_id)

        result["workflow_id"] = workflow_id
        result["started_at"] = started_at
        result["session_id"] = session_id

        return result

    def _create_and_monetize(self, params: dict, **kwargs) -> dict:
        """Workflow: generate creative asset → list for sale → provision payment link."""
        asset_type = params.get("asset_type", "image")
        prompt = params.get("prompt", "abstract digital art")
        price_usd = params.get("price_usd", 10)

        return {
            "ok": True,
            "workflow": "create_and_monetize",
            "steps": [
                {
                    "step": 1,
                    "action": "create",
                    "tool": "studio_render_image",
                    "status": "ready",
                    "detail": f"Generate {asset_type}: {prompt}",
                },
                {
                    "step": 2,
                    "action": "list",
                    "tool": "studio_operator",
                    "status": "ready",
                    "detail": f"List asset for ${price_usd} USD on marketplace",
                },
                {
                    "step": 3,
                    "action": "provision_payment",
                    "tool": "studio_provision_payment",
                    "status": "ready",
                    "detail": f"Buyer provisions ${price_usd} via Stripe Link",
                },
                {
                    "step": 4,
                    "action": "deliver",
                    "tool": "studio_operator",
                    "status": "gated",
                    "detail": "On payment confirmation, deliver asset to buyer",
                },
            ],
            "revenue_model": "direct_sale",
            "price_usd": price_usd,
        }

    def _provision_and_render(self, params: dict, **kwargs) -> dict:
        """Workflow: provision payment → use it to pay for rendering services."""
        prompt = params.get("prompt", "futuristic city at sunset")
        render_budget = params.get("render_budget_usd", 5)

        return {
            "ok": True,
            "workflow": "provision_and_render",
            "steps": [
                {
                    "step": 1,
                    "action": "provision_payment",
                    "tool": "studio_provision_payment",
                    "status": "ready",
                    "detail": f"Provision ${render_budget} for rendering services",
                },
                {
                    "step": 2,
                    "action": "render",
                    "tool": "studio_render_image",
                    "status": "ready",
                    "detail": f"Render: {prompt}",
                },
                {
                    "step": 3,
                    "action": "display",
                    "tool": "studio_visualizer",
                    "status": "ready",
                    "detail": "Push result to canvas",
                },
            ],
            "cost_model": "pay_per_render",
            "budget_usd": render_budget,
        }

    def _full_automation(self, params: dict, **kwargs) -> dict:
        """Workflow: full autonomous creative studio — plan, create, sell, reinvest."""
        niche = params.get("niche", "digital art")
        daily_budget = params.get("daily_budget_usd", 50)

        return {
            "ok": True,
            "workflow": "full_automation",
            "steps": [
                {"step": 1, "action": "plan", "tool": "studio_nvidia_infer", "status": "ready",
                 "detail": f"Use NVIDIA Nemotron to plan {niche} content strategy"},
                {"step": 2, "action": "provision", "tool": "studio_provision_payment", "status": "ready",
                 "detail": f"Provision daily budget of ${daily_budget}"},
                {"step": 3, "action": "create", "tool": "studio_render_image", "status": "ready",
                 "detail": "Generate creative assets"},
                {"step": 4, "action": "list", "tool": "studio_operator", "status": "ready",
                 "detail": "List assets on marketplace"},
                {"step": 5, "action": "observe", "tool": "studio_visualizer", "status": "ready",
                 "detail": "Track sales and performance on canvas"},
                {"step": 6, "action": "reinvest", "tool": "studio_operator", "status": "gated",
                 "detail": "Reinvest revenue into next creation cycle"},
            ],
            "business_model": "autonomous_creative_studio",
            "daily_budget_usd": daily_budget,
            "niche": niche,
        }

    def list_workflows(self, args: dict = None, **kwargs) -> dict:
        """List all available workflows and their requirements."""
        return {
            "ok": True,
            "tool": "studio_list_workflows",
            "workflows": [
                {
                    "name": "create_and_monetize",
                    "description": "Generate a creative asset and list it for sale",
                    "required_tools": ["studio_render_image", "studio_provision_payment"],
                    "requires_keys": ["FAL_KEY"],
                },
                {
                    "name": "provision_and_render",
                    "description": "Provision Stripe payment and use it to pay for rendering",
                    "required_tools": ["studio_provision_payment", "studio_render_image"],
                    "requires_keys": [],
                },
                {
                    "name": "full_automation",
                    "description": "Full autonomous creative studio: plan, create, sell, reinvest",
                    "required_tools": ["studio_nvidia_infer", "studio_provision_payment", "studio_render_image"],
                    "requires_keys": ["NVIDIA_API_KEY"],
                },
            ],
        }
