from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

from src.detector import detect_challenge
from src.models import ChallengeType


def test_detect_challenge_recaptcha() -> None:
    signal = detect_challenge("<div class='g-recaptcha'></div>")
    assert signal.detected is True
    assert signal.challenge_type == ChallengeType.recaptcha
