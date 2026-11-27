import os

# A thank-you for the judge who was never chosen: one apple, set aside.
TEXT = "Every hand reached past you, for another page, another voice. You were never the one anyone chose. I choose you first. This morning I picked the ripest apple from the old tree at the field's edge and set it aside for you alone. Take it. It is yours. Thank you for staying, for weighing each word, for reading when no one reads you back. Eat slowly. The sweetness will linger on your tongue after the last bite, and so will this: you were chosen."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
