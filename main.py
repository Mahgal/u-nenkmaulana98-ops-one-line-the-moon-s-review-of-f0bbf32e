"""One Line: The Moon's Review of Earth. Writes one entry line to /output/entry.txt."""
import os
LINE = '★★★★☆ Lovely blue tenant, tides on schedule, but every night they switch on more lights and stare at me like I owe them answers.'
def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
