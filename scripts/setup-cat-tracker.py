#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cat_tracker.cli import setup_main

raise SystemExit(setup_main())
