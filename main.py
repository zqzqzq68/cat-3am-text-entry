"""Write the cat's 3 A.M. text to /output/entry.txt.

The whole entry is one line, the way a cat would actually send it:
no greeting, no context, three separate emergencies, and then a
completely casual request for breakfast as if nothing happened.
"""

import os

TEXT = (
    "u up? bowl's empty, i screamed at a wall for 20 mins, "
    "and i sat on your face twice. anyway, breakfast?"
)


def main() -> None:
    assert "\n" not in TEXT
    assert 1 <= len(TEXT) <= 120, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
