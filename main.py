import os

text = (
    "There are quiet structures that anchor every ordinary hour without ever "
    "demanding applause. The slight tension in a door hinge holding it steady "
    "against a draft; the tiny rubber bumper on a cabinet door absorbing "
    "impact before it rattles the room. Sidewalk expansion joints breathe "
    "silently beneath hurried footsteps, absorbing the shifting earth so the "
    "stride remains unbroken. A rubber band coiled in a desk drawer keeps "
    "stray slips of paper gathered, patient and unnoticed until needed. "
    "These small, uncelebrated mechanics do not ask for praise or recognition. "
    "They simply endure, holding the fragile seams of the day together in "
    "quiet competence, letting the world move forward without friction."
)

print(f"Length: {len(text)}")
assert 550 <= len(text) <= 700, f"Length {len(text)} out of bounds [550, 700]"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)
