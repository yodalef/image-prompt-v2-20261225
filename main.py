import os

ENTRY = (
    "[subject] off-center, eye level, late sun from left, clutter behind, "
    "long shadow toward camera, candid photo\n"
    "long shadow toward camera"
)
LIMIT = 140


def main():
    assert len(ENTRY) <= LIMIT, len(ENTRY)
    assert ENTRY.count("\n") == 1
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
