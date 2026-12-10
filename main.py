"""Funniest Error Message for Real Life Wins.

The program writes one entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it to stdout.
"""

import os

# Error 408 is the HTTP "Request Timeout" code: the joke maps
# an unanswered message onto a timeout, so the code and the human
# behaviour line up.
SENTENCE = 'Error 408: Reply timeout — the human read your message 3 days ago, meant to answer, and has now forgotten it entirely (ERR_READ_408).'

OUTPUT_NAME = "entry.txt"


def entry_path() -> str:
    """Return the path the harness reads the entry text from."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, OUTPUT_NAME)


def main() -> None:
    path = entry_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
