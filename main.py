import os

ENTRY = (
    "I opened the fridge at midnight for water and surfaced twenty minutes "
    "later clutching shredded cheese like I'd been caught shoplifting from myself."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
