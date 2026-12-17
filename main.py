"""A single response designed to shut down a group-chat argument, at most 280 characters and 25 words."""

import os

ENTRY = "Everyone stop — my mom just joined and is reading this whole thread. Say hi to Mom."

assert 1 <= len(ENTRY) <= 280, len(ENTRY)
assert len(ENTRY.split()) <= 25, len(ENTRY.split())
assert "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")
