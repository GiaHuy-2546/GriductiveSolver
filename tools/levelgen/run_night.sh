#!/bin/bash
# Nightmare (Sunday-like) batch: ./run_night.sh [seconds]
T=${1:-900}
cd "$(dirname "$0")/../.."
export PYTHONIOENCODING=utf-8 SAMPLES=${SAMPLES:-16}
while read size theme seed; do
  py -m tools.levelgen.gen --size $size --tier nightmare --theme $theme --seed $seed --time $T > tools/levelgen/logs/${size}_nightmare_${theme}.log 2>&1 &
done <<'LIST'
3 tiem_kem 41
3 thu_vien_dem 42
4 xuong_gom 43
4 ban_thuyen 44
5 tram_xe_lua 45
5 ngay_hoi_lang 46
LIST
wait
