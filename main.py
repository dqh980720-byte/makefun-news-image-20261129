#!/usr/bin/env python3
"""Submission program for the news-image-20261129 bounty.

Takes the front page image shipped in this repository and places
a copy at /output/entry.png, where the grading sandbox looks for
it. Nothing is drawn, fetched or randomised here: copying the
bundled file means both graded runs produce identical bytes.
Only the Python standard library is used.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
BUNDLED = os.path.join(HERE, "frontpage.png")
DESTINATION = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    shutil.copyfile(BUNDLED, DESTINATION)
    size = os.path.getsize(DESTINATION)
    print("wrote", DESTINATION, size, "bytes")


if __name__ == "__main__":
    main()
