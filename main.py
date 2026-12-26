import os

LINE = (
    "I wasn't asleep — I was beta-testing the meeting's silent mode, "
    "and the drool on my notebook is just user feedback."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
