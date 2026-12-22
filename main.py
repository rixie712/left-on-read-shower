import os

LINE = "Left on read, I rehearsed my comeback in the shower until the shampoo bottle asked me to keep it brief."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
