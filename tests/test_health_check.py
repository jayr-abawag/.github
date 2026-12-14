"""Contract: deadline-based post-deploy health check."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DEPLOY = yaml.safe_load(
    (ROOT / ".github" / "workflows" / "helm-deploy.yml").read_text()
)
APP = (ROOT / ".github" / "workflows" / "helm-app.yml").read_text()


def test_new_inputs_with_defaults():
    cin = DEPLOY["on"]["workflow_call"]["inputs"]
    assert cin["healthCheckTimeoutSeconds"]["default"] == 300
    assert cin["healthCheckIntervalSeconds"]["default"] == 15
    assert "healthCheckRetries" not in cin


def test_loop_is_deadline_based():
    text = (ROOT / ".github" / "workflows" / "helm-deploy.yml").read_text()
    assert "HEALTH_CHECK_DEADLINE" in text and "HEALTH_CHECK_INTERVAL" in text
    assert "healthCheckRetries" not in text


def test_helm_app_forwards():
    assert "healthCheckTimeoutSeconds" in APP and "healthCheckIntervalSeconds" in APP
