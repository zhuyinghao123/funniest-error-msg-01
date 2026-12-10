"""Funniest Error Message for Real Life Wins: a program that writes one text to /output/entry.txt.

The competition's harness runs this program in a sandbox; it writes the
entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and also prints it to stdout.
"""

import os

# Error 408 is the HTTP "Request Timeout" code: the joke maps an
# unanswered message onto a timeout, so the code and the human
# behaviour line up.
SENTENCE = 'Error 408: Reply timeout — the human read the message, meant to answer, and has now forgotten it entirely (ERR_READ_408).'


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
