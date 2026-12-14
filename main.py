import os
import shutil

# A flour-dusted kitchen robot hoists its lopsided sourdough loaf.
# The picture ships in the repo as loaf.jpg (1024x1024, under 1 MiB);
# this program copies it to the entry path the judge reads.
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "loaf.jpg")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SOURCE, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
