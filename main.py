"""Entry for make.fun competition u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31: writes the entry text to /output/entry.txt."""
import os

TEXT = "Morning, gorgeous — coffee's on, keys by the door, and yes, that toothpaste spot is part of your charm."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
