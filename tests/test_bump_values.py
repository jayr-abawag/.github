"""Contract: rerun-friendly bump-values."""

from pathlib import Path

ACTION = (
    Path(__file__).resolve().parents[1]
    / "actions"
    / "helm"
    / "bump-values"
    / "action.yml"
).read_text()


def test_already_pinned_is_notice_not_error():
    assert "::notice::" in ACTION and "already deployed" in ACTION
    assert "nothing to deploy" not in ACTION  # old hard error gone
    assert (
        ACTION.count("exit 1") == 0
        or "already deployed" not in ACTION.split("exit 1")[0]
    )
