"""Small Refactor, 214 Files, One Line.

make.fun bounty: write the funniest one-line commit message an AI agent
could post after its 'small refactor' touched 214 files.

Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
not only whitespace. The judge compares entries two at a time against the
published brief; the sharpest line wins.
"""

LINE = "small refactor: 214 files moved, 0 lines understood, tests still pass (somehow)"
# 79 characters: deadpan understatement against 214 files, in commit voice,
# with a cheerful sign-off that admits nothing. No trailing newline is
# written to /output/entry.txt, per the sealed gate.


def main() -> None:
    import os

    assert 1 <= len(LINE) <= 140 and LINE.strip(), "sealed gate: 1-140 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
