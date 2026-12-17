import os

TEXT = (
    "I didn't vanish, I resigned: every storm you held me over your head "
    "like a promotion, then left me dripping in a bucket — so I caught a "
    "taxi to the beach, where rain is just weather."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
