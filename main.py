"""Empty Mug, 3 PM: one text from a mug begging for a refill."""
import os

LINE = (
    "3pm check-in: i'm empty, your last good idea was at 9:47, "
    "and the kettle is right there pretending not to know us."
)


assert 1 <= len(LINE) <= 160, len(LINE)


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
