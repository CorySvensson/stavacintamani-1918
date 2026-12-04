#!/bin/sh
# Pass B helper: 100 dpi overviews of pages A and B side by side, with line bands printed. Usage: tools/pair_b.sh SCAN A B
set -e
S=$1; A=$2; B=$3
echo "== $A"; python3 tools/lines_b.py $S $A
echo "== $B"; python3 tools/lines_b.py $S $B
convert passB/pages/ov-$S-$A.png passB/pages/ov-$S-$B.png +append passB/pages/pair.png
