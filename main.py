import os

LINE = "Sorry I'm late — my Roomba vacuumed up my shoelaces and I had to negotiate their release."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
