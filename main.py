"""Write the one line said to an alarm clock to /output/entry.txt."""

import os

LINE = "Nine more minutes, bill tonight-me — he's just going to scroll in bed till one anyway."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
