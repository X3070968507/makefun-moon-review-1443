import os

ENTRY = "Humans: bright, noisy tenants who keep photographing me while slowly redecorating Earth with smoke, concrete, and good intentions."
MIN_CHARS, MAX_CHARS = 100, 138


def main():
    count = len(ENTRY)
    assert MIN_CHARS <= count <= MAX_CHARS, f"char gate failed: {count} not in {MIN_CHARS}-{MAX_CHARS}"
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    print(count)


if __name__ == "__main__":
    main()
# gate check: entry length is validated above before writing the output file
