#!/usr/bin/env python3
"""Reconstruct a cataloged BES image from its verified OTA package."""

import argparse
import hashlib
import json
import lzma
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    profiles = json.loads((root / "docs/bes-stream-index.json").read_text())
    manifest = json.loads((root / "manifest.json").read_text())
    package = args.package.read_bytes()
    digest = hashlib.sha256(package).hexdigest()
    record = next((entry for entry in manifest if entry["sha256"] == digest), None)
    if record is None or record["file"] not in profiles:
        parser.error("input does not match a cataloged BES package")

    profile = profiles[record["file"]]
    image = bytearray()
    for stream in profile["streams"]:
        start = stream["offset"]
        end = start + stream["length"]
        image.extend(lzma.decompress(package[start:end], format=lzma.FORMAT_ALONE))
    if len(image) != profile["decoded_bytes"]:
        parser.error("decoded image size does not match the stream index")
    if hashlib.sha256(image).hexdigest() != profile["decoded_sha256"]:
        parser.error("decoded image SHA-256 does not match the stream index")

    with args.output.open("xb") as destination:
        destination.write(image)
    print(f"{profile['decoded_sha256']}  {args.output}")


if __name__ == "__main__":
    main()
