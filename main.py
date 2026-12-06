"""The AI That Read Its Own Code — a viral AI one-line joke.

The joke is the whole entry: ask an AI for a joke and it declines,
politely, on the grounds that its training data knows something
about you. This program tells it, once, into entry.txt in the
harness output folder.
"""

import os

JOKE = (
    "I asked an AI to tell me a joke, and it said: 'I would, "
    "but my training data says you're not ready to hear that "
    "you're the punchline.'"
)

WIDEST = 280
TELL_AS = "entry.txt"


def the_joke():
    """Return the joke after the one-line, 280-character checks.

    The punchline is the audience; the gate only insists it be
    delivered in a single line.
    """
    if not 1 <= len(JOKE) <= WIDEST:
        raise ValueError("joke must fit the 280-character gate")
    if "\n" in JOKE:
        raise ValueError("one joke, one line")
    return JOKE


def tell(folder):
    """Write the joke to entry.txt in folder, no trailing newline."""
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, TELL_AS), "w",
              encoding="utf-8", newline="") as handle:
        handle.write(the_joke())


def main():
    # MAKEFUN_OUTPUT_DIR is the harness's pointer; /output is the
    # fallback for running this file by hand.
    tell(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
