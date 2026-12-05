import os
from pathlib import Path
from shutil import copyfile


def main():
    source = Path(__file__).with_name("entry.png")
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output.mkdir(parents=True, exist_ok=True)
    destination = output / source.name
    if destination.exists() and source.samefile(destination):
        return
    copyfile(source, destination)


if __name__ == "__main__":
    main()
