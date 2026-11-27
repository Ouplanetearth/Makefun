import os

text = (
    "After the day everything fell apart, you sat across the kitchen table in silence, "
    "listening to the quiet hum of the fridge. There were no words offered, no advice given, "
    "and no questions asked. She just quietly peeled a small tangerine, the soft tear of "
    "the peel breaking the air, set half on a paper napkin beside your hand, and stayed "
    "until your breathing slowed. Years later, every memory of what went wrong that week "
    "has completely dissolved. What remains is only the bright scent of citrus clinging "
    "to your fingers, and the sudden realization of how bearable the morning felt."
)

print(f"Length: {len(text)}")
assert 1 <= len(text) <= 1000

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)
