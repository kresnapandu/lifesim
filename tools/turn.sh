#!/bin/bash
# Run one year of a run once all 8 decisions are in; print the summary, decision errors and key events.
# Usage: tools/turn.sh [RUN_DIR]   (default runs/run1)
cd "$(dirname "$0")/.." || exit 1
RUN=${1:-runs/run1}
read -r Y DONE < <(python -c "
import json,sys; sys.path.insert(0,'.')
from engine import params as P
s=json.load(open('$RUN/state.json',encoding='utf-8')); print(P.START_YEAR+s['turn'], int(s['turn']>=P.N_TURNS))" | tr -d '\r')
if [ "$DONE" = "1" ]; then echo "Run $RUN is already finished (age 40)."; exit 0; fi
n=$(ls "$RUN/decisions/$Y"/*.json 2>/dev/null | wc -l)
if [ "$n" -lt 8 ]; then echo "only $n/8 decisions for $Y"; exit 1; fi
PYTHONIOENCODING=utf-8 python -m engine step "$RUN" | grep -v "^Next reports"
N=$((Y+1))
if [ ! -d "$RUN/reports/$N" ]; then echo "--- final year: no $N reports (see $RUN/summary.md)"; exit 0; fi
echo "--- decision errors (reports $N):"
grep -H "⚠ Your decision" "$RUN/reports/$N"/*.md | sed "s#$RUN/reports/##" | head -20
echo "--- key events:"
grep -hE "^- (HIRED|LAID OFF|GRADUATED|PASSED|Graduated|DIVORCED|MARRIED|Child #|Bought|BURNOUT|Serious illness|Scammed|Forced to borrow|DEFAULT|FLPP subsidy)" "$RUN/reports/$N"/*.md | head -20
