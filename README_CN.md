# 麒麟 970 的 Linux 4.9.148 root 内核（BakaSU + SUSFS）

[English](README.md)

基于 EMUI 9 底包的麒麟 970 设备用 Linux 4.9.148 root 内核，华为 P20 国行（EML-AL00，代号 emily）的
Pixel Experience 13 非官方移植用的就是它。在 P20 + EMUI 9.1.0.312 底包上测试过；其他 EMUI 9 底包的
麒麟 970 机型理论上也能用，但没测过。固件包不在本仓库里。构建过程由 DeepSeek 辅助。

- Linux 4.9.148，基于华为公开的 EMUI 9 内核源码
- 内置 BakaSU（KernelSU 分支）— GPL-3.0，见 `KernelSU/LICENSE`
- SUSFS v2.3.0 补丁（simonpunk 的 susfs4ksu）— 见 `fs/susfs.c`、`include/linux/susfs.h`
- defconfig：`arch/arm64/configs/merge_kirin970_defconfig`
- 用 aarch64-linux-gnu-gcc 11.5 编译

## 编译

```bash
export ARCH=arm64
export CROSS_COMPILE=aarch64-linux-gnu-
make merge_kirin970_defconfig
make -j$(nproc) Image.gz
```

编译出来的 `arch/arm64/boot/Image.gz` 就是设备树里用的 `TARGET_PREBUILT_KERNEL`。

## 许可

- 内核：GPL-2.0，见 `COPYING`
- KernelSU / BakaSU：GPL-3.0，见 `KernelSU/LICENSE`
- SUSFS 补丁：见源码里的许可文件和 susfs4ksu 项目

## 致谢

- 华为 — 原始 4.9 内核源码
- tiann/KernelSU — KernelSU
- Baka-SU/BakaSU — 这里用的 KernelSU 分支
- simonpunk/susfs4ksu — SUSFS v2.3.0
- DeepSeek — 辅助构建
