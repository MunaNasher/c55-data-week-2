"""Pure transform functions over a list of dicts.

Tasks (see chapter Task 3):
  Build at least these four pure, composable transforms. Each MUST:
    - take a list of dicts and return a NEW list (never mutate the input)
    - be free of I/O (no file reads, no prints)
    - be testable with hand-rolled data (see tests/test_transforms.py)

Each function must return a new list of new dicts, not mutate the input
rows in place. The chapter (Functional Composition) shows the canonical
pattern; the auto-grader checks that you used it inside the function
bodies, not just in prose.
"""

import os
from dotenv import load_dotenv

load_dotenv()

def _required(name: str) -> str:
    """Read an env var; fail loudly if missing."""
    # TODO 2: Read os.environ[name]
    value = os.environ.get(name)
    if value is None:
        raise ValueError(
            f"Missing required environment variable: '{name}'. "
            f"Please check your .env file or refer to .env.example."
        )
    return value

# TODO 3: Replace placeholders
INPUT_PATH: str = _required("INPUT_PATH")
OUTPUT_PATH: str = _required("OUTPUT_PATH")