#!/usr/bin/env python3
"""Name the Robot Band — make.fun entry.

Writes one line to /output/entry.txt: a funny name for a band made of
robots, plus a few words on its hit song. 89 characters, plain ASCII,
no trailing newline.

The joke: a boy band named for buffering whose hit single is still
loading — number one since 2019 and still loading.
Built under the make.fun sweep: the buffering angle was unclaimed —
the field's real entries both mined error-code/malfunction puns.
"""

import os

ENTRY = "The Buffering Boys - hit single 'Still Loading', number one since 2019 and still loading."


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-200 UTF-8 chars.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
