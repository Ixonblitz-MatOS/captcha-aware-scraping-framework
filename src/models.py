"""Typed models for challenge-aware scraping workflows."""

from __future__ import annotations

from enum import Enum

from pydantic import BaseModel


class ChallengeType(str, Enum):
    none = "none"
    recaptcha = "recaptcha"
    turnstile = "turnstile"
    unknown = "unknown"


class ChallengeSignal(BaseModel):
    detected: bool
    challenge_type: ChallengeType = ChallengeType.none
    reason: str = ""


class WorkflowResult(BaseModel):
    success: bool
    attempts: int
    records: list[dict]
    challenge_events: list[str]
    error: str | None = None
