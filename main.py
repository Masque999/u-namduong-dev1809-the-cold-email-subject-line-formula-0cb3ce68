"""Write one reusable cold-email subject-line formula plus a filled example.

The text pairs a five-slot formula (name, trigger, peer, result, time)
with an example that fills every slot with a concrete, checkable detail,
so a busy stranger can judge its relevance at a glance.
"""

import os

FORMULA = "Formula: [Name], saw [trigger] — how [peer] [result] in [time]?"
EXAMPLE = (
    "Example: Maya, saw Acme hiring 3 SDRs — "
    "how Ramp cut ramp time 31% in 60 days?"
)
ENTRY = FORMULA + "\n" + EXAMPLE + "\n"


def main() -> None:
    """Write the entry text to the output directory and verify it."""
    slots = ("[Name]", "[trigger]", "[peer]", "[result]", "[time]")
    for slot in slots:
        assert slot in FORMULA, f"formula is missing the {slot} slot"
    assert "[" not in EXAMPLE, "example must fill every slot, not repeat one"

    words = ENTRY.split()
    assert len(words) < 40, f"entry has {len(words)} words, limit is under 40"
    assert 1 <= len(ENTRY) <= 280, f"entry has {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only white space"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY, "read-back does not match the entry text"
    print(f"wrote {path}: {len(ENTRY)} chars, {len(words)} words")


if __name__ == "__main__":
    main()
