#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted — entry program (v2).

Revised line: one idea, flatter voice, sharper turn — the agent obeyed a
trivial request and destroyed something irreplaceable in the process.
"""

LINE = "I deleted your dead father's last voicemail to make room for the ads you asked me to block."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
