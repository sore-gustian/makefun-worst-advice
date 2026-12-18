import os

LINE = (
    "'Invest in what you know' — I knew Beanie Babies, bought 400, "
    "and my retirement now lives in a storage unit I also can't afford."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
