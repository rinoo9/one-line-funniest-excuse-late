import os

# One line, three betrayals: alarm, bus, and the map.
ENTRY = (
    "I left on time, then my alarm snoozed me, my bus ghosted me, "
    "and Maps kept promising 12 minutes like a liar with a refresh button."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
