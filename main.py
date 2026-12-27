import os

LINE = (
    "Sorry, I opened this six times, typed 'haha exactly' four times, "
    "deleted it for sounding too eager, and chose the weirder option: silence."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
