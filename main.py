import os

ENTRY = "Excellent thumbs, disappointing knees; anxiety came preinstalled with no manual, yet sunsets keep patching the bugs: ★★★★☆"

assert "\n" not in ENTRY
assert len(ENTRY) <= 180
assert len(ENTRY.split()) <= 25

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
