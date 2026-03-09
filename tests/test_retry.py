from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.retry import RetryController


def test_retry_controller_limits_attempts() -> None:
    controller = RetryController(max_attempts=2)
    assert controller.can_retry() is True
    controller.register_attempt()
    assert controller.can_retry() is True
    controller.register_attempt()
    assert controller.can_retry() is False
