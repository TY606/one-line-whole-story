"""One line, one whole story: print it, then save it to /output."""
import os

ENTRY = (
    "She kept his voicemail for eleven years, then finally pressed "
    "delete on the morning their daughter asked why Grandpa sounded "
    "so young."
)


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
