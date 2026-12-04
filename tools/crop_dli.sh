#!/bin/sh
# Pass A helper for the second scan (source/scan_dli.pdf, used only for printed pp. 88-97):
# crop of a region given in 300-dpi page coordinates, rendered at DPI (default 400).
# Usage: tools/crop_dli.sh PAGE X Y W H NAME [DPI]   -> passA/crops/NAME.png
set -e
P=$1; X=$2; Y=$3; W=$4; H=$5; N=$6; D=${7:-400}
pdftoppm -f $P -l $P -r $D -gray -png -x $((X*D/300)) -y $((Y*D/300)) -W $((W*D/300)) -H $((H*D/300)) -singlefile source/scan_dli.pdf passA/crops/$N
echo passA/crops/$N.png
