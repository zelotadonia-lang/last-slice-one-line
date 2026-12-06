"""Last Slice, One Line — entry program.

Writes exactly one line, in the voice of the last slice of pizza
nobody took, to /output/entry.txt. Deterministic: the same text on
every run. Standard library only.
"""

import os
import tempfile

TEXT = "I was saved for later, and later filed for divorce."


def main():
    # The gate accepts 1-140 characters; refuse to write anything else.
    if not 1 <= len(TEXT) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(TEXT))
    os.makedirs("/output", exist_ok=True)
    # Write atomically so a failed run can never leave a truncated entry.
    fd, tmp = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(TEXT)
        # mkstemp makes mode 0600; the grader reads entry.txt as another
        # user, so it must be world-readable before the rename.
        os.chmod(tmp, 0o644)
        os.replace(tmp, "/output/entry.txt")
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
