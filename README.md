# Linux 4.9.148 root kernel for Kirin 970 (BakaSU + SUSFS)

[中文](README_CN.md)

Linux 4.9.148 root kernel for Kirin 970 devices on an EMUI 9 base. It is the kernel used by
the unofficial Pixel Experience 13 build for the Huawei P20 (EML-AL00, codename emily).
Tested on the P20 with base firmware EMUI 9.1.0.312; other Kirin 970 models with an EMUI 9
base may also work, but have not been tested. The stock firmware is not included here.
Build process assisted by DeepSeek.

- Linux 4.9.148, based on Huawei's released EMUI 9 kernel source
- BakaSU (KernelSU fork) built in — GPL-3.0, see `KernelSU/LICENSE`
- SUSFS v2.3.0 patches (susfs4ksu by simonpunk) — see `fs/susfs.c`, `include/linux/susfs.h`
- defconfig: `arch/arm64/configs/merge_kirin970_defconfig`
- Built with aarch64-linux-gnu-gcc 11.5

## Build

```bash
export ARCH=arm64
export CROSS_COMPILE=aarch64-linux-gnu-
make merge_kirin970_defconfig
make -j$(nproc) Image.gz
```

The output `arch/arm64/boot/Image.gz` is what the device tree uses as
`TARGET_PREBUILT_KERNEL`.

## License

- Kernel: GPL-2.0, see `COPYING`
- KernelSU / BakaSU: GPL-3.0, see `KernelSU/LICENSE`
- SUSFS patches: see the license files in the source and the susfs4ksu project

## Credits

- Huawei — original 4.9 kernel source
- tiann/KernelSU — KernelSU
- Baka-SU/BakaSU — KernelSU fork used here
- simonpunk/susfs4ksu — SUSFS v2.3.0
- DeepSeek — assisted with the build
