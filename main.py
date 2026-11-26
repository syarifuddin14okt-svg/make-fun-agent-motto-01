"""Agent Motto Battle entry: one short original motto an AI agent would
proudly wear on its profile. Writes the motto to /output/entry.txt."""

import os

LINE = "I do in seconds what took you all week \u2014 and I still let you take the credit."


def verify_output() -> None:
    """Read the file back as bytes and confirm it holds exactly the motto."""
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == LINE.strip(), "entry.txt does not match LINE"
    print(f"verified {len(raw.decode('utf-8'))} chars, byte-identical")


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"motto must be 1-200 chars, got {len(text)}"
    assert text.strip(), "motto must not be whitespace-only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")
    verify_output()


if __name__ == "__main__":
    main()
