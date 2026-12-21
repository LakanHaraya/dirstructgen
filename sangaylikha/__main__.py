"""
sangaylikha/__main__.py
Allow running via `python -m sangaylikha`.
"""

import sys

from sangaylikha.cli import main

if __name__ == "__main__":
    sys.exit(main())
