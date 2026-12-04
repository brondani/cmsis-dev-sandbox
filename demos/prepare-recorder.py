from argparse import ArgumentParser
from pathlib import Path
from shutil import copyfile

IMAGE = "localhost/cmsis-dev-demo-recorder:2"
NAVIGATION = (
    "workbench.view.extension.cmsisDev",
    "workbench.view.explorer",
    "cmsisDev.workflows.focus",
    "cmsisDev.runs.focus",
    "cmsisDev.chatDiagnostics.focus",
)


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError("The demo-creator checkout does not match this recorder adapter.")
    return source.replace(old, new)


def main():
    parser = ArgumentParser(description="Prepare the sandbox's demo-creator navigation overlay.")
    parser.add_argument("checkout", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    executable = (args.checkout / "demo").read_text(encoding="utf-8")
    renderer = (args.checkout / "renderer.py").read_text(encoding="utf-8")
    manifest_commands = 'declared = {entry["command"] for entry in commands}'
    renderer = replace_once(renderer, manifest_commands, f"{manifest_commands}\n    declared.update({NAVIGATION!r})")
    executable = replace_once(executable, 'IMAGE = "localhost/demo-creator:2"', f'IMAGE = "{IMAGE}"')
    (args.output / "demo").write_text(executable, encoding="utf-8")
    (args.output / "renderer.py").write_text(renderer, encoding="utf-8")
    (args.output / "Containerfile").write_text(
        "FROM localhost/demo-creator:2\nCOPY renderer.py /opt/demo/renderer.py\n", encoding="utf-8"
    )
    copyfile(args.checkout / "recording-probe.js", args.output / "recording-probe.js")


if __name__ == "__main__":
    main()
