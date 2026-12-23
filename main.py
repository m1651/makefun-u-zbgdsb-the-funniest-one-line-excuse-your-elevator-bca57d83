import os

LINE = (
    "Ding. Sorry, I stopped here because the kid from 4 licked my 13 button "
    "for the third time this week, and I refuse to taste like grape jelly."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
