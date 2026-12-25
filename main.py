#!/usr/bin/env python3
"""One-line Wi-Fi router excuse for make.fun.

Entry: 159 chars / 159 bytes, cap 160 characters.
Router voice, a named culprit (the microwave reheating tomato
soup on the router's channel), a precise moment (9:41), paired
packet counts (14 died / 3 survived), and a last clause that
already happened: one packet texted the boss 'per my last
email.' -- the dropped call has already left a trace at work.
"""

import os
import stat

ENTRY = (
    "I cut your 9:41 call because your microwave was reheating "
    "tomato soup on my channel: 14 packets died, 3 survived, and "
    "one texted your boss 'per my last email.'"
)

assert len(ENTRY) == 159, len(ENTRY)
assert len(ENTRY.encode("utf-8")) == 159
assert 1 <= len(ENTRY) <= 160
assert "\n" not in ENTRY


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "entry"):
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
        try:
            os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        except PermissionError:
            pass
    # Echo to stdout so a local run shows exactly what was graded.
    print(ENTRY)


if __name__ == "__main__":
    main()
