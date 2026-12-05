import os
from pathlib import Path
from shutil import copyfile


def main():
    source = Path(__file__).with_name("entry.png")
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    copyfile(source, output / "entry.png")


if __name__ == "__main__":
    main()
