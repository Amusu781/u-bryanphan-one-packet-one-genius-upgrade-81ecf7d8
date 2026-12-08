"""One Packet, One Genius Upgrade — make.fun entry.

One vivid sentence naming the single best real-world upgrade that turns
a packet of instant noodles into a restaurant-grade bowl: crack an egg
into the just-drained noodles and toss with the seasoning oil and a knob
of butter until it coats like carbonara — silky, salty, steaming.
Writes exactly one line to the output file.
"""

import os
import shutil

TEXT = "Crack an egg into the just-drained noodles, toss with the seasoning oil and a knob of butter until it coats like carbonara \u2014 silky, salty, restaurant steam in ninety seconds."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output directory, never the dir itself,
    # so a stale entry from a previous run cannot survive into this one.
    # The directory itself must always remain in place.
    for entry in os.listdir(out_dir):
        path = os.path.join(out_dir, entry)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)
    assert 1 <= len(TEXT) <= 180, "entry must be 1-180 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
