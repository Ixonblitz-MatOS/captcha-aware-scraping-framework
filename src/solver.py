"""Captcha solver interface and implementations."""

from __future__ import annotations

from abc import ABC, abstractmethod

from .models import ChallengeSignal


class BaseCaptchaSolver(ABC):
    @abstractmethod
    def solve(self, signal: ChallengeSignal) -> str | None:
        """Return challenge token or None when unresolved."""


class MockSolver(BaseCaptchaSolver):
    def solve(self, signal: ChallengeSignal) -> str | None:
        if signal.detected:
            return "mock-challenge-token"
        return None


class ThirdPartySolver(BaseCaptchaSolver):
    def __init__(self, provider_name: str = "external-provider") -> None:
        self.provider_name = provider_name

    def solve(self, signal: ChallengeSignal) -> str | None:
        # Stub for provider-specific API calls.
        if signal.detected:
            return f"{self.provider_name}-token"
        return None
