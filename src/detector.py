"""Challenge detection abstraction."""

from __future__ import annotations

from .models import ChallengeSignal, ChallengeType


def detect_challenge(page_html: str) -> ChallengeSignal:
    html = page_html.lower()
    if "g-recaptcha" in html or "recaptcha" in html:
        return ChallengeSignal(detected=True, challenge_type=ChallengeType.recaptcha, reason="reCAPTCHA marker found")
    if "cf-turnstile" in html or "turnstile" in html:
        return ChallengeSignal(detected=True, challenge_type=ChallengeType.turnstile, reason="Turnstile marker found")
    if "verify you are human" in html:
        return ChallengeSignal(detected=True, challenge_type=ChallengeType.unknown, reason="Generic anti-bot challenge text")
    return ChallengeSignal(detected=False)
