#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cat_tracker.cli import add_files_main

raise SystemExit(add_files_main("out"))
