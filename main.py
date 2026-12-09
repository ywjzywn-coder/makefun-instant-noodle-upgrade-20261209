from pathlib import Path

ENTRY = "Gently brown a tablespoon of butter until it smells nutty and turns golden, then stir it into hot instant-noodle broth for silky noodles and a toasted-hazelnut aroma."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
