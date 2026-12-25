import os

ENTRY = (
    "Two stars: by December I was holding 2026 together with two hair ties, "
    "a cracked phone charger, and pure spite \u2014 and only the spite showed up on time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
