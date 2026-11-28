# Earbud firmware static analysis

## Package inventory

The inventory covers all eight OTA packages in the catalog. Five BES packages contain LZMA-alone streams. Three JieLi packages unpack as AC710N UFW containers. The inventory records per-package byte counts, SHA-256 checksums, whole-file entropy, printable string counts at a six-character minimum, and decoded sizes where available. High entropy can result from compression or other encoding and cannot establish encryption on its own. [Static inventory](static-inventory.json)

The five decoded BES images were imported into Ghidra 12.1.4 with language `ARM:LE:32:v7` and mapping base `0x2C000000`. The matching `FLASH_BASE=0x2C000000` build string supports that choice. The Buds Max case includes the stream index and an independent checksum for the decoded image. [Rea and Ghidra workflow](rea-firmware-analysis.md)

## ALT Buds version comparison

The three UFW files were decoded using the JieLi tooling in `jl-misctools`. The recovered containers include a bootloader, application, configuration files, and tone resources. The ALT Buds 021 and 025 applications were mapped at `0x0FE00100`, supported by the encoded application entry point and the number of matching pointers to strings at that base. [JieLi firmware tooling](https://github.com/kagaimiq/jl-misctools)

| ALT Buds artifact | 021 | 025 |
| --- | ---: | ---: |
| Extracted application size | 869,936 bytes | 870,428 bytes |
| Strings with a matching 32-bit pointer at the chosen base | 1,223 | 1,217 |

The other named extracted files, including the bootloader, configuration, and tones, matched byte for byte across these two packages. The applications have 835,923 differing byte positions over their shared length. A comparison of routines needs to account for address shifts and changes to code layout.

## Decompiled ALT Buds(S) excerpts

The excerpts come from the Ghidra analysis of `024-ALT_Buds_S_.ufw` (version `V0.0.2.4`) using the Pi32v2 language. They preserve Ghidra's generated names. [Ghidra pseudocode excerpts](alt-buds-s-ghidra-excerpts.txt)

| Ghidra symbol | What the pseudocode shows |
| --- | --- |
| `FUN_0fe523be` | Alternates two calls twice. The first pair uses a value loaded from a global and the second uses zero. |
| `FUN_0fe3dabe` | Invokes one routine and returns a constant zero. |

The generated names and pseudocode describe the static decompiler output. The original symbol names and application-level roles of these two routines remain unverified.

## Reproduce all five BES images

The stream index records each compressed byte range and the decoded image's expected size and SHA-256. The Python 3 decoder checks the vendor package against the catalog and validates the reconstructed image before writing it to a new file. [Stream index](bes-stream-index.json) · [Decoder](../tools/decode_bes.py)

From the repository root, run the decoder with a downloaded BES package and an unused output path.

```sh
python3 tools/decode_bes.py Mater_Buds_2_BT_OTA_N02_V1.0.0.3_date.bin master-buds-2.raw.bin
```

The decoded images are the inputs used for the Ghidra imports. This reconstruction was checked byte for byte against the archived images for Buds Max, Master Buds 2, Master Buds Open Ear, ALT Clip, and ALT Buds Open.
