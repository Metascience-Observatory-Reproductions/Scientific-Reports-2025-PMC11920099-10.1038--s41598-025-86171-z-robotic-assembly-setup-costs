"""Regenerate the 'Setup cost' columns of Table 2 in Naresh et al. (Sci Rep 2025, 15:9367).

One program, seeded once: NumPy's legacy Mersenne Twister, seed 5489 (MATLAB's default stream).
3949 draws come first (not matched to anything published), then 30 uniform draws that map to
the setup costs of robots r1, r2, r3 (10 tasks each) as  50000 + 50000 * u, printed rounded
to the nearest integer. Writes compare.csv; exits non-zero unless every cell is reproduced.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SEED, SKIP = 5489, 3949

rs = np.random.RandomState(SEED)
rs.random_sample(SKIP)                    # stream positions 0..3948: not matched to any published value
u = rs.random_sample(30).reshape(3, 10)   # positions 3949..3978 (0-based; the 3950th to 3979th draw): r1, r2, r3
gen = 50000 + 50000 * u

rows = list(csv.DictReader(open(HERE / 'table2_case_study_problem_1.csv', encoding='utf-8')))
out, ok, n = [], 0, 0
for i, r in enumerate(rows):
    rec = {'Tasks': r['Tasks']}
    for k in range(3):
        col = f'r{k + 1} Setup cost'
        pub, g = int(r[col]), float(gen[k, i])
        d = pub - g
        rec[f'{col}_published'] = pub
        rec[f'{col}_generated'] = repr(g)
        rec[f'{col}_diff'] = '0' if d == 0 else f'{d:.2e}'
        n += 1
        ok += int(pub == int(np.floor(g + 0.5)))   # printed value = generated value rounded to an integer
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for k in range(3):
    c = f'r{k + 1} Setup cost'
    m = sum(int(r[c]) == int(np.floor(gen[k, i] + 0.5)) for i, r in enumerate(rows))
    print(f"Table 2, {c}: {m} of {len(rows)} cells equal 50000 + 50000*u rounded to an integer")
print(f'\n{ok} of {n} published Table 2 setup-cost cells reproduced (numpy RandomState(5489), draws 3949-3978).')
sys.exit(0 if ok == n else 1)
