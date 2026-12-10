import os

LINE = "Sorry I'm late — a toddler pressed every button in the elevator, then took my hand like we'd agreed to see all nineteen floors through together."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
