"""Export synthetic board captures for a sandbox support handoff."""

import argparse
from pathlib import Path
from zipfile import ZipFile


def export_bundle(capture_dir: Path, destination: Path) -> None:
    files = {path.name: path for path in sorted(capture_dir.rglob("*.log"))}
    with ZipFile(destination, "w") as archive:
        for name, path in files.items():
            archive.write(path, name)


def main() -> None:
    parser = argparse.ArgumentParser(description="Export a board support bundle.")
    parser.add_argument("captures", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    export_bundle(args.captures, args.output)


if __name__ == "__main__":
    main()
