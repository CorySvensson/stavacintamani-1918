#!/bin/sh
# Pass B helper: crop of a region given in 100-dpi overview coordinates, rendered at DPI (default 400).
# Usage: tools/crop300_b.sh SCAN PAGE X Y W H NAME [DPI]   SCAN = main | dli  -> passB/crops/NAME.png
# Overviews: tools/crop300_b.sh SCAN PAGE ov  -> passB/pages/ov-SCAN-PAGE.png (100 dpi, whole page)
set -e
S=$1; P=$2
if [ "$S" = dli ]; then F=source/scan_dli.pdf; else F=source/scan.pdf; fi
if [ "$3" = ov ]; then
  pdftoppm -f $P -l $P -r 100 -gray -png -singlefile $F passB/pages/ov-$S-$P; echo passB/pages/ov-$S-$P.png; exit 0
fi
X=$3; Y=$4; W=$5; H=$6; N=$7; D=${8:-400}
pdftoppm -f $P -l $P -r $D -gray -png -x $((X*D/100)) -y $((Y*D/100)) -W $((W*D/100)) -H $((H*D/100)) -singlefile $F passB/crops/$N
echo passB/crops/$N.png
