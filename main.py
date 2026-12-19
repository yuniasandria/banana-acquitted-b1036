import os

LINE = (
    "The self-checkout accused my banana of being an unexpected item, "
    "and security took eleven minutes to acquit it."
)


def main():
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
