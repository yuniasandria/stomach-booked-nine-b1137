import os

LINE = "Calling in sick: my stomach has booked 9 urgent meetings today, all in the same small room, and none of them can be moved to Zoom."


def target_path():
    out = os.path.expanduser(os.environ.get("ENTRY_OUT", "").strip())
    if out:
        if out.lower().endswith(".txt"):
            return out
        return os.path.join(out, "entry.txt")
    return "/output/entry.txt"


def write_entry(path):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


def main():
    path = target_path()
    try:
        write_entry(path)
    except OSError:
        if not os.environ.get("ENTRY_OUT"):
            try:
                write_entry(os.path.join(os.getcwd(), "entry.txt"))
            except OSError:
                pass


if __name__ == "__main__":
    main()
