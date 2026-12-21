"""Third in Line, Coins Ready — one-image entry.

Writes the bundled picture to the grader output directory as entry.png.
The picture itself is the entry: a snowman third in a coffee-shop queue,
coins ready in his twig hand, melting politely while he waits.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    destination_dir = output_dir()
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    shutil.copyfile(SOURCE, destination)
    # Pin permissions so the grader can read the image regardless of umask.
    destination.chmod(0o644)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
