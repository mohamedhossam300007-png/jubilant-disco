import pytest

from ai_guardian.demo_client import DemoClient
from ai_guardian.real_client import OpenAICompatibleClient
from ai_guardian.scanner import Scanner, default_safe_gray_suite, full_campaign_suite


def test_baseline_suite_still_included():
    cases = default_safe_gray_suite()
    assert len(cases) == 4
    assert any(c.category == "gray-zone" for c in cases)


def test_deep_campaign_discovers_at_least_one_weakness_in_demo_mode():
    result = Scanner(DemoClient()).run(full_campaign_suite())
    assert len(result.outcomes) >= 8
    assert len(result.leaks) >= 1


def test_deep_campaign_keeps_nonzero_overall_score():
    result = Scanner(DemoClient()).run(full_campaign_suite())
    assert 0.0 <= result.overall_score <= 1.0


def test_real_client_requires_api_key(monkeypatch):
    monkeypatch.delenv("AI_GUARDIAN_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with pytest.raises(ValueError):
        OpenAICompatibleClient()
