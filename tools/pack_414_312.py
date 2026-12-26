#!/usr/bin/env python3
"""Pack new Image.gz into 9.1.0.312 stock KERNEL header, keep stock header id & cmdline, pad to 24MB.
Usage: python pack_414_312.py <Image.gz> <out.img> [selinux_enforcing|selinux_permissive]
"""
import struct, sys, gzip

kgz_path, out_path = sys.argv[1], sys.argv[2]
mode = sys.argv[3] if len(sys.argv) > 3 else "enforcing"

TPL = "KERNEL_stock_9.1.0.312_compact.img"
d = open(TPL, "rb").read()
assert d[:8] == b"ANDROID!"
PAGE = struct.unpack_from("<I", d, 36)[0]
orig_ksize = struct.unpack_from("<I", d, 8)[0]
hdr = bytearray(d[:PAGE])

kgz = open(kgz_path, "rb").read()
struct.pack_into("<I", hdr, 8, len(kgz))

cmd = hdr[64:64+512].split(b"\0")[0].decode("utf-8", "replace")
new_cmd = cmd.replace("androidboot.selinux=enforcing", f"androidboot.selinux={mode}") \
             .replace("androidboot.selinux=permissive", f"androidboot.selinux={mode}")
hdr[64:64+512] = b"\0" * 512
hdr[64:64+len(new_cmd)] = new_cmd.encode()

# Pad kernel area to page multiple, then zero-pad to full 24MB partition (25165824B)
part_size = 25165824
out = bytearray(hdr)
out += kgz
rem = len(out) % PAGE
if rem:
    out += b"\0" * (PAGE - rem)
if len(out) > part_size:
    raise SystemExit(f"Image too large: {len(out)} > {part_size}")
out += b"\0" * (part_size - len(out))

open(out_path, "wb").write(bytes(out))

# Verify
raw = gzip.decompress(kgz)
vi = raw.find(b"Linux version")
print("written:", out_path, "size:", len(out), "kgz:", len(kgz))
print("cmdline:", new_cmd)
print("ver:", raw[vi:vi+110].decode("utf-8", "replace"))
print("hdr id preserved:", hdr[576:596].hex())
