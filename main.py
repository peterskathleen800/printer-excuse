import os
# The Printer Excuse Open — one-line entry, 103 chars.
# The joke: the printer dying mid-print is the only performance
# review that ever arrives on time. Deterministic: same line every run.
LINE = "I was printing my self-review when the printer died. That's the most direct feedback I've had all year."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
