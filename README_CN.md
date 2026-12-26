# 麒麟 970 的 Linux 4.9.148 root 内核（BakaSU v1.0.0 + SUSFS v2.4.0）

[English](README.md)

基于 EMUI 9 底包的麒麟 970 设备用 Linux 4.9.148 root 内核，源码来自华为公开的 EMUI 9 内核。
已在华为 P20 国行（EML-AL00，代号 emily）+ EMUI 9.1.0.312 底包上实测通过（解锁态
`ro.boot.flash.locked=0`、`verifiedbootstate=orange`）。其他 EMUI 9 底包的麒麟 970 机型理论上
也能用，但未实测。固件包不在本仓库里。

## 版本说明（v1.0.0-bakasu-susfs2.4.0）

- **Linux 4.9.148**，基于华为官方 EMUI 9 内核源码
- 内置 **BakaSU v1.0.0 正式版**（commit `5a0e8dd6cbfe62690d8060a3c3e98d35fe686eac`，GPL-3.0）
- **SUSFS v2.4.0 正式版** Non-GKI 4.9 回移植（来自 `JackA1ltman/NonGKI_Kernel_Build_2nd` @ `9cf4a5c`，
  上游 `simonpunk/susfs4ksu`），在纯净 4.9.148 基线上干净重打，并补齐华为源码差异适配
- 集成 BakaSU SUSFS 内联钩子：`kernel/sys.c`、`fs/exec.c`、`fs/open.c`、`fs/read_write.c`、
  `fs/stat.c`、`kernel/reboot.c`、`drivers/input/input.c`
- 保留上一版全部去华为 root 检测 / 校验定制：defconfig 关闭 `CONFIG_TEE_ANTIROOT_CLIENT`、
  `CONFIG_HISI_HHEE`、`CONFIG_HUAWEI_PROC_CHECK_ROOT`、`CONFIG_HW_ROOT_SCAN`、
  `CONFIG_HISI_RO_LSM_HOOKS`、`CONFIG_HUAWEI_HIDESYMS`、`CONFIG_HWAA`、`CONFIG_HIVIEW_SELINUX`、
  `CONFIG_HUAWEI_SELINUX_DSM`、`CONFIG_HKIP_ATKINFO`、`CONFIG_HW_KERNEL_STP`、`CONFIG_INTEGRITY`、
  `CONFIG_DM_VERITY_AVB`、`CONFIG_DM_VERITY_HW_RETRY`，以及 `drivers/md/dm-verity-target.c` 的
  `MOD_DM_VERITY_BYPASS`
- **不含 Android 16 兼容补丁**
- defconfig：`arch/arm64/configs/merge_kirin970_defconfig`
- 编译工具链：`aarch64-linux-gnu-gcc 11.4.0`（Ubuntu 22.04）

## 编译

```bash
export ARCH=arm64
export CROSS_COMPILE=aarch64-linux-gnu-
make merge_kirin970_defconfig
make -j$(nproc) Image.gz
```

`arch/arm64/boot/Image.gz` 即设备树里使用的 `TARGET_PREBUILT_KERNEL`。
如需生成带 9.1.0.312 原厂头、可直接刷入 `kernel` 分区的 24MB 镜像：

```bash
python3 tools/pack_414_312.py arch/arm64/boot/Image.gz kernel.img enforcing
```

## 刷入

仅限已解锁 Bootloader 的设备（fastboot 显示 `FB LockState: UNLOCKED` / `USER LockState: UNLOCKED`，
或系统内 `ro.boot.flash.locked=0`）。刷前请先备份原版 `kernel` 分区。

```bash
fastboot flash kernel kernel.img
fastboot reboot
```

## 许可

- 内核：GPL-2.0，见 `COPYING`
- KernelSU / BakaSU：GPL-3.0，见 `KernelSU/LICENSE`
- SUSFS 补丁：见源码里的许可文件和 susfs4ksu 项目

## 致谢

- 华为 — 原始 4.9.148 内核源码
- tiann/KernelSU — KernelSU
- Baka-SU/BakaSU — BakaSU v1.0.0 正式版
- simonpunk/susfs4ksu — SUSFS
- JackA1ltman/NonGKI_Kernel_Build_2nd — SUSFS v2.4.0 Non-GKI 4.9 回移植
