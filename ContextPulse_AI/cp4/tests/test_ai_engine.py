import copy

from app import ai_engine
from app.core import BASE_EVENT


def test_build_prompt_excludes_privacy_and_source_fields():
    prompt = ai_engine.build_prompt(BASE_EVENT, "az")
    assert "screen_capture" not in prompt
    assert "vscode-extension" not in prompt
    assert "processRefund" in prompt
