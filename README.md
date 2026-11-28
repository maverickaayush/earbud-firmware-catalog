# Noise and ALT earbud firmware catalog

Eight over-the-air (OTA) firmware packages for seven earbud models, including two versions for ALT Buds. The packages are hosted on the Noise firmware CDN under `/production/noise_audio/`. This repository records their vendor URLs, filenames, sizes, and SHA-256 checksums.

## Firmware packages

| Model | Recorded version | Package | Bytes |
| --- | --- | --- | ---: |
| Buds Max | `2.0.2` | [`OTA_SM_709_test_git9861e1d_20251208.bin`](https://firmwares-cdn.gonoise.com/production/noise_audio/buds_max/OTA_SM_709_test_git9861e1d_20251208.bin) | 1,368,160 |
| Master Buds 2 | `V1.0.0.3` | [`Mater_Buds_2_BT_OTA_N02_V1.0.0.3_date.bin`](https://firmwares-cdn.gonoise.com/production/noise_audio/master_buds2/Mater_Buds_2_BT_OTA_N02_V1.0.0.3_date.bin) | 1,959,622 |
| Master Buds Open Ear | `V3.1.0.25` | [`Master_Buds_Open_EAR_OTA_V3.1.0.25.bin`](https://firmwares-cdn.gonoise.com/production/noise_audio/bridgeport/Master_Buds_Open_EAR_OTA_V3.1.0.25.bin) | 1,107,298 |
| ALT Buds Open | `V0.0.0.49` | [`V64.6.0.49_XH70_OWS_apk_ota.bin`](https://firmwares-cdn.gonoise.com/production/noise_audio/alt_ows/V64.6.0.49_XH70_OWS_apk_ota.bin) | 711,857 |
| ALT Clip | `V0.0.0.43` | [`V63.6.0.43_OC32B_CLIP_apk_ota.bin`](https://firmwares-cdn.gonoise.com/production/noise_audio/alt_clip/V63.6.0.43_OC32B_CLIP_apk_ota.bin) | 711,073 |
| ALT Buds(S) | `V0.0.2.4` | [`024-ALT_Buds_S_.ufw`](https://firmwares-cdn.gonoise.com/production/noise_audio/alt_buds_s/024-ALT_Buds%28S%29.ufw) | 2,007,104 |
| ALT Buds | `V0.0.2.1` | [`021-ALT_Buds.ufw`](https://firmwares-cdn.gonoise.com/production/noise_audio/alt_buds/021-ALT_Buds.ufw) | 2,230,880 |
| ALT Buds | `V0.0.2.5` | [`025-ALT_Buds.ufw`](https://firmwares-cdn.gonoise.com/production/noise_audio/alt_buds/025-ALT_Buds.ufw) | 2,231,392 |

All eight vendor downloads matched the recorded checksums on 2026-11-28.

The ALT Buds(S) link uses the vendor filename `024-ALT_Buds(S).ufw`. Save it as `024-ALT_Buds_S_.ufw` to match the checksum file. Model names for Buds Max, Master Buds 2, and Master Buds Open Ear were inferred from their CDN paths or filenames. Versions are those recorded in the source manifest.

## Verify a download

Download a package from the table and save it alongside [SHA256SUMS](SHA256SUMS). From that directory, run:

```sh
sha256sum --check --ignore-missing SHA256SUMS
```

The checksums identify the cataloged bytes. Use the vendor's update process to determine device compatibility. For scripting, see [manifest.json](manifest.json).

## Research write-up

The Rea and Ghidra write-up documents how to reconstruct and inspect the Buds Max firmware image. [Offline firmware analysis with Rea](docs/rea-firmware-analysis.md)

The static analysis notes cover all eight firmware packages, compare two ALT Buds versions, and include selected ALT Buds(S) Ghidra pseudocode. [Earbud firmware static analysis](docs/earbud-static-analysis.md)
