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


def main():
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
