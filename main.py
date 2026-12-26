import os

# The plant keeps a petty ledger: one leaf spent per cat nap defended,
# the account empty on day twelve, and the cat's new habit as the bill
# the owner now sleeps in.
LINE = (
    "Your twelve days in Kyoto cost me a leaf every time your cat tried "
    "to nap on your white sofa; I ran out of leaves on day twelve, and "
    "she now sheds only on your pillow, where your face goes."
)


def main():
    # Gate guard: 1-200 UTF-8 characters, exactly one sentence.
    assert 1 <= len(LINE) <= 200
    assert LINE.endswith(".")
    assert sum(LINE.count(mark) for mark in ".!?") == 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Judged file must be world-readable regardless of the umask.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
