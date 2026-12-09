import os

PARTS = [
    "I sniffed the milk, recoiled, ",
    "then asked my brother ",
    "to sniff it too, ",
    "because suffering ",
    "needs a witness.",
]


def entry_text():
    return "".join(PARTS)


def output_dir():
    return os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )


def main():
    text = entry_text()
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
