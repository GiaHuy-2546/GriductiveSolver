#!/bin/bash
# launches one generator per planned level in parallel: ./run_all.sh [seconds]
T=${1:-900}
cd "$(dirname "$0")/../.."
export PYTHONIOENCODING=utf-8 SAMPLES=${SAMPLES:-16}
while read size tier theme seed; do
  py -m tools.levelgen.gen --size $size --tier $tier --theme $theme --seed $seed --time $T > tools/levelgen/logs/${size}_${tier}_${theme}.log 2>&1 &
done <<'LIST'
3 easy dong_ho 11
3 medium xe_buyt 12
3 medium ho_ca 13
3 hard dam_cuoi 14
3 hard tiem_hoa 15
4 easy rap_chieu 21
4 medium tha_dieu 22
4 medium hieu_sach 23
4 hard ben_pha 24
4 hard nau_an 25
5 easy den_long 31
5 medium cap_treo 32
5 medium banh_chung 33
5 hard nha_ga 34
5 hard cho_tet 35
LIST
wait
