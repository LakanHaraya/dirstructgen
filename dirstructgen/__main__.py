"""
dirstructgen/__main__.py
Allow running via `python -m dirstructgen`.
"""

import sys

from dirstructgen.cli import main

if __name__ == "__main__":
    sys.exit(main())
