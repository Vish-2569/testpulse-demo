import os
import random

import pytest


def test_inventory_sync_is_flaky():
    """Deliberately flaky test for the TestPulse demo."""
    rate = float(os.getenv("FLAKY_RATE", "0.3"))
    if random.random() < rate:
        pytest.fail("Simulated inventory sync timeout")
