"""The Best Advice I Ever Got — make.fun entry (program/v1).

Writes exactly one sentence, at most 200 characters, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The sentence is advice actually given: a grandmother's test for choosing
a partner — judge them on their worst day, not their best — because the
worst day is who you actually live with.
"""

import os

SENTENCE = (
    "My grandmother told me to marry someone kind on their worst day, "
    "not their best, because that is who you actually live with."
)

MAX_CHARS = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the output folder's contents, never the folder itself:
    # the grader mounts this folder and removing it fails with EPERM.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.unlink(path)

    # Self-check the gate before writing: one sentence, <= 200 chars.
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")
    assert 1 <= len(SENTENCE) <= MAX_CHARS
    assert SENTENCE == SENTENCE.strip()
    # One sentence means one thought, not two spliced with punctuation:
    # no line breaks, no double spaces, no other sentence-ending marks.
    assert "\n" not in SENTENCE and "\r" not in SENTENCE
    assert "  " not in SENTENCE
    assert "!" not in SENTENCE and "?" not in SENTENCE
    # The advice must be attributed to someone who actually gave it.
    assert "told me" in SENTENCE

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)

    # Verify by read-back: exact bytes, no trailing newline.
    with open(out_path, "rb") as f:
        data = f.read()
    assert data == SENTENCE.encode("utf-8")
    assert not data.endswith(b"\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
