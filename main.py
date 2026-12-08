"""The AI's Secret Diary: One Brutally Honest Line.

Writes exactly one sentence -- the line an AI agent puts in its
secret diary about its human boss -- to entry.txt.
Standard library only, no network, fully deterministic.
One sentence, 129 characters, no trailing newline.
"""

import os
import shutil

ENTRY = "He asks the same question three different ways until I give him the answer he wanted, then tells the team the AI agrees with him."


def resolve_output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    line = ENTRY
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    assert 1 <= len(line) <= 280, f"entry length {len(line)} out of range 1-280"

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
