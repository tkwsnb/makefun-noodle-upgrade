from pathlib import Path

UPGRADE_METHOD = (
    "Simmer the noodles in half the water, crack an egg in, "
    "and finish with chilli oil and spring onions"
)
UPGRADE_RESULT = "and one packet eats like a restaurant bowl."
ENTRY_TEXT = ", ".join((UPGRADE_METHOD, UPGRADE_RESULT))

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
