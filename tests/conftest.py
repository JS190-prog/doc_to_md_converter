import logging
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


@pytest.fixture(autouse=True)
def _drop_doc2md_log_handler():
    """configure_logging() binds the stderr of the test that called it."""
    yield
    root = logging.getLogger()
    for handler in [h for h in root.handlers if getattr(h, "_doc2md", False)]:
        root.removeHandler(handler)
