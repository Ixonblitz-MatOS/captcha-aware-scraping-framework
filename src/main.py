"""CLI entrypoint for challenge-aware scraping framework."""

from __future__ import annotations

import argparse
import json
import logging
import os
from pathlib import Path

from dotenv import load_dotenv

from .retry import RetryController
from .solver import MockSolver
from .workflow import run_workflow


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="CAPTCHA-aware scraping framework demo")
    parser.add_argument("--target-url", default=None)
    parser.add_argument("--simulate-challenge", action="store_true")
    return parser.parse_args()


def setup_logger() -> logging.Logger:
    logger = logging.getLogger("captcha_framework")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s"))
    logger.addHandler(handler)
    return logger


def main() -> int:
    load_dotenv()
    args = parse_args()
    logger = setup_logger()

    target_url = args.target_url or os.getenv("TARGET_URL", "https://example-protected-site.local")
    max_retries = int(os.getenv("MAX_RETRIES", "3"))

    result = run_workflow(
        target_url=target_url,
        solver=MockSolver(),
        retry_controller=RetryController(max_attempts=max_retries),
        logger=logger,
        simulate_challenge=args.simulate_challenge,
    )

    Path("demo").mkdir(parents=True, exist_ok=True)
    Path("demo/workflow_result.json").write_text(result.model_dump_json(indent=2), encoding="utf-8")

    if not result.success:
        Path("screenshots").mkdir(parents=True, exist_ok=True)
        Path("screenshots/challenge_page.html").write_text(
            "<html><body>challenge evidence placeholder</body></html>", encoding="utf-8"
        )
        logger.error("Workflow failed after %d attempts", result.attempts)
        logger.error(json.dumps(result.model_dump(), indent=2))
        return 1

    logger.info("Workflow succeeded in %d attempts", result.attempts)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
