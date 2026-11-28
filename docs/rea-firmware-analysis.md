# Offline firmware analysis with Rea

This write-up documents offline inspection of the Noise Buds Max earbud firmware with Rea and Ghidra. The work used Rea CLI `6.8.0`, Ghidra `12.1.4`, and JDK 21 on Linux. Rea is maintained upstream by morluto. [Rea upstream](https://github.com/morluto/rea)

## Noise Buds Max

The catalog's Buds Max entry records OTA version `2.0.2`. The OTA package contains 20 LZMA-alone streams. The stream index records each stream's byte offset and compressed length in the original download. Decoding and concatenating them in file order yields a 2,492,136-byte raw image. [Vendor download and package checksum](../README.md#firmware-packages) · [Stream index](buds-max-lzma-streams.json)

The image contains a `FLASH_BASE=0x2C000000` build string. The analysis used that value as a caller-supplied mapping and entry address and selected the ARM raw-binary profile. Ghidra reported language `ARM:LE:32:v7`, loader `BinaryLoader`, one mapped RAM segment starting at `0x2C000000`, 2,552 procedures, and 7,831 defined strings. These counts describe the static import under that profile. The mapped address comes from the analysis configuration and the build string.

### Reproduce the Buds Max import

From the repository root, save the vendor package as `OTA_SM_709_test_git9861e1d_20251208.bin` and verify it with `sha256sum --check --ignore-missing SHA256SUMS`. Run the following with Python 3.

```sh
python3 - <<'PY'
import hashlib
import json
import lzma
from pathlib import Path

package = Path("OTA_SM_709_test_git9861e1d_20251208.bin").read_bytes()
streams = json.loads(Path("docs/buds-max-lzma-streams.json").read_text())
image = bytearray()
for stream in streams:
    start = stream["offset"]
    end = start + stream["length"]
    image.extend(lzma.decompress(package[start:end], format=lzma.FORMAT_ALONE))

expected = "879dd9270e1554446cb135d93fa5a719b6dd47d70128bd37f604ae536fde6bdd"
if hashlib.sha256(image).hexdigest() != expected:
    raise SystemExit("Decoded image checksum mismatch")
Path("buds-max.raw.bin").write_bytes(image)
PY
```

Use Node.js 22.23.4 or another version accepted by the pinned Rea package. Set the paths to your JDK 21 and Ghidra 12.1.4 installations before running the import.

```sh
export JAVA_HOME=/path/to/jdk-21
export GHIDRA_INSTALL_DIR=/path/to/ghidra_12.1.4_PUBLIC
export PATH="$JAVA_HOME/bin:$PATH"

npx --yes --package rea-agents@6.8.0 rea inspect buds-max.raw.bin \
  --target-format raw-binary --architecture arm --entry-point 0x2c000000 \
  --provider ghidra --format md
```

The initial firmware-region inspection through Binwalk failed in the local setup. The documented import uses the decoded image and Ghidra's raw-binary loader. Reset behavior, memory-mapped I/O, and boot sequencing require runtime evidence.
