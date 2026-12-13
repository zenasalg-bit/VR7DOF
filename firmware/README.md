# VR7DOF Firmware for Xiaomi Redmi 9

**Release:** 0.2.0-dev  
**Channel:** Developer Preview  
**Device:** Xiaomi Redmi 9 (`lancelot`)

## Included in this preview

- Device profile in `device.json`.
- MCP tool `vr7dof_firmware_target`, which reports the declared target.
- Existing VR7DOF WebXR demo and MCP bridge.

## Not included

This is **not a flashable ROM release**. No ROM ZIP, system image, boot image, recovery image, or OTA package has been built or tested. The repository does not yet contain a complete Android device build tree or verified release artifacts.

## Device identity

The target is Xiaomi Redmi 9 (`lancelot`), MediaTek Helio G80, ARM64. Do not confuse it with Redmi Note 9 (`merlinx`) or another similarly named model. Confirm the exact model code and codename before any future device-specific development.

## Upstream references

- Device tree: https://github.com/LineageOS/android_device_xiaomi_lancelot
- Device documentation: https://blob.lineageos.org/preview/wiki/505004/devices/lancelot/

Use the current upstream build guide and its stated base-firmware requirements. Device tree, kernel, vendor files, and Android branch must match.

## Build and release status

| Component | Status |
|---|---|
| Redmi 9 device profile | Added |
| MCP target-reporting tool | Added |
| Complete Android source integration | Not complete |
| Reproducible ROM build | Not configured |
| Device testing | Not done |
| Signed release artifacts | Not available |
| OTA delivery | Not configured |

A real ROM release requires a compatible build environment, the complete matching source tree and vendor dependencies, a successful build, and testing on the exact device. Do not install an unverified image or relock a modified bootloader. Back up important data and have a knowledgeable adult supervise any device modification.
