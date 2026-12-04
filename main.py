"""Publish the finished artwork as the competition entry file.

Running this module copies ``news.png`` — the completed image stored
next to this file — into the output directory under the name
``entry.png``. That is the whole job, and it is done with a straight
byte copy on purpose: the picture is final when it lands in this
repository, and re-encoding it on the way out could only risk changing
pixels, colours or file size. What was made and reviewed is exactly
what gets submitted.

Where the copy goes is controlled by the ``MAKEFUN_OUTPUT_DIR``
environment variable; when the variable is absent the program writes
to ``/output``. The destination folder is created when needed. Only
the standard library is used, there is no network access, and the
program has no randomness, so it behaves identically on every run.
"""

from pathlib import Path
import os
import sys

IMAGE_NAME = "news.png"
ENTRY_NAME = "entry.png"
FALLBACK_OUTPUT_DIR = "/output"
ENV_VAR_NAME = "MAKEFUN_OUTPUT_DIR"


def output_directory():
    """Pick the output directory, honouring the environment override."""
    from_env = os.environ.get(ENV_VAR_NAME)
    if from_env:
        return Path(from_env)
    return Path(FALLBACK_OUTPUT_DIR)


def files_match(first, second):
    """Check that two files are byte-identical copies of each other.

    The sizes are compared before the contents so that an obviously
    wrong copy is rejected without reading both files in full; the
    byte comparison that follows catches any subtler difference.
    """
    if first.stat().st_size != second.stat().st_size:
        return False
    return first.read_bytes() == second.read_bytes()


def main():
    source = Path(__file__).resolve().parent / IMAGE_NAME
    target_dir = output_directory()
    target = target_dir / ENTRY_NAME

    if not source.is_file():
        print(f"missing source image: {source}", file=sys.stderr)
        return 1

    target_dir.mkdir(parents=True, exist_ok=True)
    target.write_bytes(source.read_bytes())

    if not files_match(source, target):
        print(
            f"verification failed: {target} is not identical to {source}",
            file=sys.stderr,
        )
        return 1

    print(f"entry written to {target} (byte-identical to source)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
