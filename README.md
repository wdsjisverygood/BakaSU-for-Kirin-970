# Linux 4.9.148 root kernel for Kirin 970 (BakaSU v1.0.0 + SUSFS v2.4.0)

[中文](README_CN.md)

Linux 4.9.148 root kernel for Kirin 970 devices on an EMUI 9 base, built from Huawei's released
EMUI 9 kernel source. Tested on Huawei P20 (EML-AL00, codename emily) with base firmware
EMUI 9.1.0.312, with the bootloader unlocked (`ro.boot.flash.locked=0`, `verifiedbootstate=orange`).
Other Kirin 970 models on an EMUI 9 base may work, but are untested. Stock firmware is not included.

## Release notes (v1.0.0-bakasu-susfs2.4.0)

- **Linux 4.9.148**, based on Huawei's official EMUI 9 kernel source
- **BakaSU v1.0.0** (official stable release, commit `5a0e8dd6cbfe62690d8060a3c3e98d35fe686eac`, GPL-3.0) built in
- **SUSFS v2.4.0** stable Non-GKI 4.9 backport (`JackA1ltman/NonGKI_Kernel_Build_2nd` @ `9cf4a5c`,
  `susfs4ksu` by simonpunk), cleanly re-applied on top of stock 4.9.148 plus Huawei-specific adaptations
- BakaSU SUSFS inline hooks integrated into `kernel/sys.c`, `fs/exec.c`, `fs/open.c`,
  `fs/read_write.c`, `fs/stat.c`, `kernel/reboot.c`, `drivers/input/input.c`
- Huawei anti-root / verified-boot checks disabled in defconfig (same customizations as the previous
  release: `CONFIG_TEE_ANTIROOT_CLIENT`, `CONFIG_HISI_HHEE`, `CONFIG_HUAWEI_PROC_CHECK_ROOT`,
  `CONFIG_HW_ROOT_SCAN`, `CONFIG_HISI_RO_LSM_HOOKS`, `CONFIG_HUAWEI_HIDESYMS`, `CONFIG_HWAA`,
  `CONFIG_HIVIEW_SELINUX`, `CONFIG_HUAWEI_SELINUX_DSM`, `CONFIG_HKIP_ATKINFO`,
  `CONFIG_HW_KERNEL_STP`, `CONFIG_INTEGRITY`, `CONFIG_DM_VERITY_AVB`, `CONFIG_DM_VERITY_HW_RETRY`),
  plus `MOD_DM_VERITY_BYPASS` in `drivers/md/dm-verity-target.c`
- **No Android 16 compatibility** patches included
- defconfig: `arch/arm64/configs/merge_kirin970_defconfig`
- Built with `aarch64-linux-gnu-gcc 11.4.0` (Ubuntu 22.04)

## Build

```bash
export ARCH=arm64
export CROSS_COMPILE=aarch64-linux-gnu-
make merge_kirin970_defconfig
make -j$(nproc) Image.gz
```

`arch/arm64/boot/Image.gz` is the kernel used as `TARGET_PREBUILT_KERNEL` in the device tree.
To generate the 24 MB flashable `kernel` partition image with the stock EMUI 9.1.0.312 header:

```bash
python3 tools/pack_414_312.py arch/arm64/boot/Image.gz kernel.img enforcing
```

## Flash

Only for unlocked bootloader (`fastboot getvar all` shows `FB LockState: UNLOCKED` /
`USER LockState: UNLOCKED`, or `ro.boot.flash.locked=0` in system). Back up the original `kernel`
partition first.

```bash
fastboot flash kernel kernel.img
fastboot reboot
```

## License

- Kernel: GPL-2.0, see `COPYING`
- KernelSU / BakaSU: GPL-3.0, see `KernelSU/LICENSE`
- SUSFS patches: see the license files in the source and the susfs4ksu project

## Credits

- Huawei — original 4.9.148 kernel source
- tiann/KernelSU — KernelSU
- Baka-SU/BakaSU — BakaSU v1.0.0
- simonpunk/susfs4ksu — SUSFS
- JackA1ltman/NonGKI_Kernel_Build_2nd — SUSFS v2.4.0 Non-GKI 4.9 backport
