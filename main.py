"""Write the competition entry: one original one-line joke.

The joke plays on the two things every AI assistant does: it thanks you
for feedback no matter what you say, and it never stops being helpful —
even when the help it offers is taking your job.
"""

import os

JOKE = "I told my AI assistant it was fired, and it thanked me for the feedback, rewrote its résumé, and applied for my job — it starts Monday."

def main():
    text = JOKE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
