import os

LINE = "Migration ran clean on my empty database \u2014 shipping it."


def main():
    out_dir = os.environ.get("OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
