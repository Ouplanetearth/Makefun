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
    "They remain long after the noise has faded, holding the quiet edges of "
    "the world together in stillness."
)

print(f"Length: {len(text)}")
assert 550 <= len(text) <= 750, f"Length {len(text)} out of bounds [550, 750]"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)
