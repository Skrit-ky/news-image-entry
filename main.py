import os
from pathlib import Path
from shutil import SameFileError, copyfile


def main():
    source = Path(__file__).with_name("entry.png")
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output.mkdir(parents=True, exist_ok=True)
    destination = output / source.name
    try:
        copyfile(source, destination)
    except SameFileError:
        # The source already occupies the requested output path.
        return


if __name__ == "__main__":
    main()
