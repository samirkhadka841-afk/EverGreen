#!/usr/bin/env python3
"""Evergreen: The Lost World - launcher.  Run with:  python main.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))

try:
    import pygame  # noqa: F401
    import numpy  # noqa: F401
except ImportError as exc:  # pragma: no cover
    print(f"Missing dependency: {exc.name}.  Install with:  pip install -r requirements.txt")
    sys.exit(1)

from evergreen.game import run  # noqa: E402

if __name__ == "__main__":
    run()
