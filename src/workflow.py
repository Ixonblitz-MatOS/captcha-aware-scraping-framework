"""Workflow orchestration for challenge-aware scraping."""

from __future__ import annotations

import logging

import requests

from .detector import detect_challenge
from .models import WorkflowResult
from .retry import RetryController
from .solver import BaseCaptchaSolver


def run_workflow(
    target_url: str,
    solver: BaseCaptchaSolver,
    retry_controller: RetryController,
    logger: logging.Logger,
    simulate_challenge: bool = False,
) -> WorkflowResult:
    records: list[dict] = []
    events: list[str] = []

    while retry_controller.can_retry():
        retry_controller.register_attempt()
        logger.info("Starting attempt %d", retry_controller.attempts)

        try:
            if simulate_challenge and retry_controller.attempts == 1:
                html = "<html><div class='g-recaptcha'></div></html>"
            else:
                response = requests.get(target_url, timeout=15)
                response.raise_for_status()
                html = response.text

            signal = detect_challenge(html)
            if signal.detected:
                events.append(f"Challenge detected: {signal.challenge_type}")
                token = solver.solve(signal)
                if not token:
                    events.append("Solver returned no token")
                    continue
                events.append("Challenge solved; resuming workflow")
                continue

            records.append({"title": "page_processed", "source": target_url})
            return WorkflowResult(success=True, attempts=retry_controller.attempts, records=records, challenge_events=events)
        except Exception as exc:
            logger.warning("Attempt %d failed: %s", retry_controller.attempts, exc)
            events.append(f"Attempt error: {exc}")

    return WorkflowResult(
        success=False,
        attempts=retry_controller.attempts,
        records=records,
        challenge_events=events,
        error="Max retries exceeded",
    )
