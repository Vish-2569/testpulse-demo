import time

import pytest


@pytest.mark.timeout(2)
def test_inventory_api_responds():
    """Deliberate timeout for the TestPulse demo."""
    time.sleep(5)
