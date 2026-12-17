import os

LINE = (
    "New rule: whoever types next hosts Christmas, cooks for fourteen, "
    "and tells Grandma why her 2019 fruitcake is still in the freezer."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
