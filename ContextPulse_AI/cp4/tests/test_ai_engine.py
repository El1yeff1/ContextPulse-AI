import copy

from app import ai_engine
from app.core import BASE_EVENT


def test_build_prompt_excludes_privacy_and_source_fields():
    prompt = ai_engine.build_prompt(BASE_EVENT, "az")
    assert "screen_capture" not in prompt
    assert "vscode-extension" not in prompt
    assert "processRefund" in prompt


def test_english_fallback_mentions_key_facts():
    text = ai_engine.fallback_text(BASE_EVENT, "en")
    assert "`processRefund`" in text
    assert "`TS2345`" in text
    assert "PR #412" in text


def test_validate_rejects_wrong_pr_number():
    ok, why = ai_engine.validate("PR #999 has comments.", BASE_EVENT)
    assert not ok
    assert "PR" in why


def test_validate_rejects_wrong_error_code():
    ok, _ = ai_engine.validate("Error TS9999 is open.", BASE_EVENT)
    assert not ok


def test_generate_reminder_without_key_uses_fallback(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    res = ai_engine.generate_reminder(copy.deepcopy(BASE_EVENT), "az")
    assert res["source"] == "fallback"
    assert res["code"] == "no_key"
    assert res["validated"] is True


def test_validate_rejects_overlong_text():
    ok, _ = ai_engine.validate("a" * 701, BASE_EVENT)
    assert not ok
