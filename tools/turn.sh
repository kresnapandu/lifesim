#!/bin/bash
# Jalankan satu tahun sebuah run bila 8 keputusan lengkap; cetak ringkasan, error keputusan, dan peristiwa penting.
# Pakai: tools/turn.sh [RUN_DIR]   (default runs/run1)
cd "$(dirname "$0")/.." || exit 1
RUN=${1:-runs/run1}
read -r Y DONE < <(python -c "
import json,sys; sys.path.insert(0,'.')
from engine import params as P
s=json.load(open('$RUN/state.json',encoding='utf-8')); print(P.START_YEAR+s['turn'], int(s['turn']>=P.N_TURNS))" | tr -d '\r')
if [ "$DONE" = "1" ]; then echo "Run $RUN sudah selesai (umur 40)."; exit 0; fi
n=$(ls "$RUN/decisions/$Y"/*.json 2>/dev/null | wc -l)
if [ "$n" -lt 8 ]; then echo "baru $n/8 keputusan untuk $Y"; exit 1; fi
PYTHONIOENCODING=utf-8 python -m engine step "$RUN" | grep -v "^Laporan"
N=$((Y+1))
if [ ! -d "$RUN/reports/$N" ]; then echo "--- tahun terakhir: tidak ada laporan $N (lihat $RUN/summary.md)"; exit 0; fi
echo "--- error keputusan (laporan $N):"
grep -H "⚠ Keputusanmu" "$RUN/reports/$N"/*.md | sed "s#$RUN/reports/##" | head -20
echo "--- peristiwa penting:"
grep -hE "^- (DITERIMA|KENA PHK|LULUS|Lulus|BERCERAI|Menikah|MENIKAH|Anak ke|Membeli|BURNOUT|Sakit berat|Tertipu|Terpaksa pinjol|GAGAL|Subsidi FLPP)" "$RUN/reports/$N"/*.md | head -20
