"""Save the burnt rice in three steps.

Duel: three short numbered steps beat a paragraph (skimmable mid-panic)
and beat one-liners (the finger-above-crust detail needs its own beat).
Revision: IO fix only -- output dir from MAKEFUN_OUTPUT_DIR with /output
fallback, umask 022, chmod 644; TEXT unchanged.
"""
import os

TEXT = (
    "1. Off heat, lid off, don't stir: let smoke escape, not soak in.\n"
    "2. Spoon only pale top rice into a clean bowl, stopping a finger "
    "above crust; leave dark bits behind.\n"
    "3. Cover with bread or a clean towel 5 minutes to absorb burnt "
    "smell, then fluff gently."
)


def output_dir():
    """Where the grader expects entry.txt.

    MAKEFUN_OUTPUT_DIR wins when set (local runs, sandboxed checks);
    the bare /output mount is the fallback the harness provides.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(text, directory):
    """Write text as entry.txt inside directory, world-readable.

    The umask is pinned before creating anything so the file mode
    does not depend on the caller's shell, and chmod afterwards
    covers the case where entry.txt already existed with a
    stricter mode from an earlier run.
    """
    os.umask(0o022)
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    write_entry(TEXT, output_dir())


if __name__ == "__main__":
    main()
