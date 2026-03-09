"""Retry state machine for interrupted workflows."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class RetryController:
    max_attempts: int
    attempts: int = 0

    def can_retry(self) -> bool:
        return self.attempts < self.max_attempts

    def register_attempt(self) -> None:
        self.attempts += 1
