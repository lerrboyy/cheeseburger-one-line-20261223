import os
import stat

LINE = (
    "Toast soft bun; sear 45g beef patty thin, salt, 60s/side, "
    "drape American cheese; ketchup, mustard, 2 pickles, "
    "rehydrated onion; wrap 1 min: tangy steam-melt."
)
MAX_CHARS = 160
REQUIRED = ("bun", "patty", "cheese", "pickles", "onion", "ketchup", "mustard")


def output_dir():
    if os.path.isdir("/output"):
        return "/output"
    path = os.path.join(os.getcwd(), "output")
    os.makedirs(path, exist_ok=True)
    return path


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, limit {MAX_CHARS}")
    if "\n" in text or text != text.strip():
        raise ValueError("line must be one trimmed line")
    text.encode("ascii")  # byte count equals char count for the gate
    missing = [word for word in REQUIRED if word not in text]
    if missing:
        raise ValueError(f"missing classic elements: {missing}")


def main():
    validate(LINE)
    folder = output_dir()
    for name in os.listdir(folder):
        target = os.path.join(folder, name)
        if os.path.isfile(target):
            os.remove(target)
    dest = os.path.join(folder, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    os.chmod(dest, 0o644)
    with open(dest, encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE:
        raise ValueError("read-back mismatch")
    if stat.S_IMODE(os.stat(dest).st_mode) != 0o644:
        raise ValueError("entry.txt mode is not 0644")
    print(len(LINE), LINE)


if __name__ == "__main__":
    main()
