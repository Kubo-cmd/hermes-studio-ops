"""Tests for the Operator archetype (earn/spend/run workflows)."""

import pytest
from hermes_studio.archetypes.operator import Operator


class TestOperatorWorkflows:
    """End-to-end workflow orchestration."""

    def setup_method(self):
        self.operator = Operator()

    def test_list_workflows(self):
        result = self.operator.list_workflows({})
        assert result["ok"] is True
        assert len(result["workflows"]) == 3
        names = [w["name"] for w in result["workflows"]]
        assert "create_and_monetize" in names
        assert "provision_and_render" in names
        assert "full_automation" in names

    def test_create_and_monetize_workflow(self):
        result = self.operator.run_workflow({
            "workflow": "create_and_monetize",
            "params": {"asset_type": "image", "prompt": "abstract art", "price_usd": 15}
        }, session_id="test-123")
        assert result["ok"] is True
        assert result["workflow"] == "create_and_monetize"
        assert result["price_usd"] == 15
        assert len(result["steps"]) == 4
        assert result["steps"][0]["action"] == "create"
        assert result["steps"][3]["action"] == "deliver"
        assert "workflow_id" in result
        assert "started_at" in result
        assert result["session_id"] == "test-123"

    def test_provision_and_render_workflow(self):
        result = self.operator.run_workflow({
            "workflow": "provision_and_render",
            "params": {"prompt": "sunset over mountains", "render_budget_usd": 5}
        })
        assert result["ok"] is True
        assert result["workflow"] == "provision_and_render"
        assert result["budget_usd"] == 5
        assert len(result["steps"]) == 3
        assert result["steps"][0]["action"] == "provision_payment"
        assert result["steps"][1]["action"] == "render"

    def test_full_automation_workflow(self):
        result = self.operator.run_workflow({
            "workflow": "full_automation",
            "params": {"niche": "digital art", "daily_budget_usd": 50}
        })
        assert result["ok"] is True
        assert result["workflow"] == "full_automation"
        assert result["niche"] == "digital art"
        assert result["daily_budget_usd"] == 50
        assert len(result["steps"]) == 6
        assert result["steps"][0]["action"] == "plan"
        assert result["steps"][0]["tool"] == "studio_nvidia_infer"
        assert result["steps"][5]["action"] == "reinvest"
        assert result["steps"][5]["status"] == "gated"

    def test_unknown_workflow(self):
        result = self.operator.run_workflow({
            "workflow": "nonexistent_workflow",
            "params": {}
        })
        assert result["ok"] is False
        assert result["error"] == "unknown_workflow"
        assert "available_workflows" in result

    def test_workflow_id_format(self):
        result = self.operator.run_workflow({
            "workflow": "create_and_monetize",
            "params": {}
        })
        assert result["workflow_id"].startswith("wf_")
        assert len(result["workflow_id"]) == 15  # "wf_" + 12 hex chars

    def test_all_workflows_have_required_fields(self):
        result = self.operator.list_workflows({})
        for wf in result["workflows"]:
            assert "name" in wf
            assert "description" in wf
            assert "required_tools" in wf
            assert "requires_keys" in wf
            assert isinstance(wf["required_tools"], list)
            assert isinstance(wf["requires_keys"], list)
