import os

# One line, one year out: commit to a side in at most 180 characters.
LINE = "Bitcoin wins the next year: AI stocks must earn back a trillion in depreciating chips, while scarcity needs no quarterly report to compound."
assert len(LINE) <= 180, "line too long"

def write_entry():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

if __name__ == "__main__":
    write_entry()
