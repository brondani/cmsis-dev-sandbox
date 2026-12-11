"""Export synthetic board captures for a sandbox support handoff."""

import argparse
from pathlib import Path
from zipfile import ZipFile


def export_bundle(capture_dir: Path, destination: Path) -> None:
    with ZipFile(destination, "w") as archive:
        for path in sorted(capture_dir.rglob("*.log")):
            member_name = path.relative_to(capture_dir).as_posix()
            archive.write(path, member_name)


def main() -> None:
    parser = argparse.ArgumentParser(description="Export a board support bundle.")
    parser.add_argument("captures", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    export_bundle(args.captures, args.output)


if __name__ == "__main__":
    main()
