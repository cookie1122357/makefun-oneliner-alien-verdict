"""One-Star Earth: An Alien's Verdict \u2014 a disappointed tourist files his complaint."""

import os

ENTRY = "One star. Advertised as a blue paradise, but the locals pay rent to live on their own planet, queue for permission to rest, and call it freedom."
LIMIT = 250


def run():
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    assert text.count(".") == 2, "entry must be no more than two sentences"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    run()
