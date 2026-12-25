import os

EXCUSE = (
    "Sorry I'm late — the turnstile held me hostage until I apologized "
    "to the whole company for yesterday's reply-all."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(EXCUSE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(EXCUSE)


if __name__ == "__main__":
    main()
