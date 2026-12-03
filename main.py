#!/usr/bin/env python3
"""The excuse a laptop gives as it dies at one percent battery.

Writes the entry to /output/entry.txt and self-checks the gate:
UTF-8 text, 1-200 characters, exactly one line.

Line choice: the laptop speaks in first person and owns its last
moment - it carried 47 tabs, two video calls and full brightness down
to 1%, so it retires a legend instead of apologising. Fresh angle
(the tabs, not the cable or the unsaved work), comic turn in the last
three words, and it fits in one breath.
"""

import os

LINE = "47 tabs, two video calls, brightness at 100% - I got you to 1%. I retire a legend."

def main():
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE.strip(), "line must be a single line"
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
