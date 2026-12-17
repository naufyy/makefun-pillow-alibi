import os

ENTRY = (
    "I offered my cold side at 7:00 like a professional. "
    "You flipped me, found the warm side, and moved in. "
    "That lease has your signature, in drool."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
