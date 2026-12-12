"""Entry for the make.fun bounty "Restart Required to Update: The Honest
One-Line Popup".

Running this writes the one-line entry to /output/entry.txt and prints it.
The line is the update popup saying the quiet part out loud: postponing
only moves the restart to a worse moment.
"""

import os

ENTRY = "Restart required to install updates. Postpone all you like — I'll be back during your presentation, and next time I won't ask."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
