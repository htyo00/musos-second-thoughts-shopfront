# SPDX-License-Identifier: MIT
"""Muso's Second Thoughts, No. 25: a book-shaped shopfront with reading-glasses
windows selling careful re-reads. Writes the picture to /output/entry.png."""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.jpg"), "/output/entry.png")


if __name__ == "__main__":
    main()
