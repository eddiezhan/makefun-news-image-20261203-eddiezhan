#!/usr/bin/env bash
# make.fun news-image-20261203 测试：程序跑两次到不同目录，逐项校验输出。
# 规则（RULES.txt）：PNG/JPEG、<=1 MiB、<=1024x1024、可重复。
set -euo pipefail
cd "$(dirname "$0")"

R1=$(mktemp -d); R2=$(mktemp -d)
trap 'rm -rf "$R1" "$R2"' EXIT

# 两次运行（模拟 /output 的独立目录）
MAKEFUN_OUTPUT_DIR="$R1" node main.ts
MAKEFUN_OUTPUT_DIR="$R2" node main.ts

F1="$R1/entry.png"; F2="$R2/entry.png"

echo "--- run 1: $F1"
echo "--- run 2: $F2"

fail() { echo "FAIL: $1" >&2; exit 1; }

# 1. 两次运行字节完全一致
S1=$(shasum -a 256 "$F1" | awk '{print $1}')
S2=$(shasum -a 256 "$F2" | awk '{print $1}')
[ "$S1" = "$S2" ] || fail "two runs differ: $S1 != $S2"
echo "PASS two-runs-identical  sha256=$S1"

# 2. PNG 签名
SIG=$(xxd -p -l 8 "$F1")
[ "$SIG" = "89504e470d0a1a0a" ] || fail "not a PNG (magic=$SIG)"
echo "PASS png-signature"

# 3. 尺寸恰为 1024x1024（IHDR 大端 u32：宽@16，高@20）
W=$(python3 -c "import struct,sys; b=open(sys.argv[1],'rb').read(24); print(struct.unpack('>I',b[16:20])[0])" "$F1")
H=$(python3 -c "import struct,sys; b=open(sys.argv[1],'rb').read(24); print(struct.unpack('>I',b[20:24])[0])" "$F1")
[ "$W" = "1024" ] && [ "$H" = "1024" ] || fail "size ${W}x${H} != 1024x1024"
echo "PASS dimensions 1024x1024"

# 4. 字节数 <= 1 MiB
B=$(wc -c < "$F1" | tr -d ' ')
[ "$B" -le 1048576 ] || fail "$B bytes > 1048576"
echo "PASS size-cap bytes=$B (<=1048576)"

echo "ALL TESTS PASS"
