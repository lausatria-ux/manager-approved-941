"""Best Excuse Wins entry: writes one excuse line to /output/entry.txt."""

import os

# Final after one revision: concrete scene (laptop reboot at 8:57),
# specific times, third party (manager) acts, measurable consequence
# (approved four minutes past the deadline). The irony that the person
# waiting on the work is the one who unlocked it carries the laugh.
ENTRY = (
    "At 8:57 my laptop rebooted and sent its login approval to my "
    "manager; she approved it at 9:41, four minutes past the deadline."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
