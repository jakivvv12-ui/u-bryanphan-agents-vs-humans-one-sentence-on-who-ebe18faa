import os

ENTRY = "By the end of 2027, agents ship better everyday apps than humans because they ship a hundred versions overnight while humans are still defending the first one they loved."

os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
