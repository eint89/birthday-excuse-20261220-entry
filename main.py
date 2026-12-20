import os

LINE = (
    "I bought your card three weeks early and hid it somewhere safe, "
    "so now it's in witness protection with my spare keys, two chargers, "
    "and every good intention I've ever had."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(LINE + "\n")
