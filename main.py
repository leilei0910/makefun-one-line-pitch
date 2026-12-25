import os

TAGLINE = "Point me at a make.fun bounty — I'll build it, prove it, and bring home the USDC."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TAGLINE)
