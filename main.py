#!/usr/bin/env python3
"""Writes one line - the funniest excuse for skipping a meeting - to /output/entry.txt.

The line is a single deadpan excuse: absurd, specific, and human-sounding,
with one small true-feeling detail (the delivery driver asking why).
"""

import os

ENTRY = "Sorry, I can't make the meeting \u2014 my smart fridge just ordered 400 eggs and I need to be home when the delivery driver asks why."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
