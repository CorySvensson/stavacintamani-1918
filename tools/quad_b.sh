#!/bin/sh
# Pass B helper: 100 dpi overviews of pages A..A+3 side by side (locating only). Usage: tools/quad_b.sh SCAN A
set -e
S=$1; A=$2; L=""
for p in $A $((A+1)) $((A+2)) $((A+3)); do
  if [ "$S" = dli ]; then F=source/scan_dli.pdf; else F=source/scan.pdf; fi
  pdftoppm -f $p -l $p -r 100 -gray -png -singlefile $F passB/pages/ov-$S-$p; L="$L passB/pages/ov-$S-$p.png"
done
montage $L -tile 4x1 -geometry 483x770+4+0 passB/pages/quad.png
for p in $A $((A+1)) $((A+2)) $((A+3)); do echo "== $p"; python3 tools/lines_b.py $S $p | awk '{printf "%s%s@%s ", $2, $3, $7}' | tr '\n' ' '; echo; done
