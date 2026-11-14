"""Consistency checks for the Table 2 reproduction; none needs a generator except where stated.
Run: python checks.py   (about a minute; one NumPy search over 2,000,000 draws)."""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def read(name):
    with open(HERE / name, encoding='utf-8') as f:
        rd = csv.reader(f)
        head = next(rd)
        return head, np.array([[float(v) for v in r] for r in rd])


h2, T2 = read('table2_case_study_problem_1.csv')
h3, T3 = read('table3_case_study_problem_2.csv')
h5, T5 = read('table5_case_study_problem_3.csv')
setup2 = T2[:, [2, 4, 6]]
time2 = T2[:, [1, 3, 5]]

print('1. Table 2 setup costs (30 values): min %d, max %d, all integers: %s' % (
    setup2.min(), setup2.max(), bool(np.all(setup2 == np.round(setup2)))))
print('   Table 2 task times: min %d, max %d. Table 3 setup costs: min %d, max %d (175 values); '
      'task times: min %d, max %d.' % (time2.min(), time2.max(), T3[:, 2::2].min(), T3[:, 2::2].max(),
                                       T3[:, 1::2].min(), T3[:, 1::2].max()))

# 2. rounding residuals against the generator (the only generator-dependent line besides 4 and 5)
rs = np.random.RandomState(5489)
rs.random_sample(3949)
gen = (50000 + 50000 * rs.random_sample(30)).reshape(3, 10).T
res = setup2 - gen
print('2. published - generated, 30 cells: min %.3f, max %.3f (rounding to an integer allows +-0.5)' % (res.min(), res.max()))
print('   lowest and highest generated: %.2f, %.2f (range of the map: 50000 to 100000)' % (gen.min(), gen.max()))

# 3. Table 5 against Table 3
same = 0
tot = 0
for i in range(25):               # Table 5 row i+1 against Table 3 row 35-i
    a = T5[i, 1:9]
    b = T3[34 - i, 1:9]           # robots r1..r4 only
    same += int(np.sum(a == b))
    tot += 8
print('3. Table 5 (case study 3, 25 tasks x 4 robots, time and setup cost) against Table 3 rows 35 down to 11, '
      'robots r1-r4: %d of %d cells equal' % (same, tot))
print('   i.e. the Table 5 setup costs and task times are Table 3 values in reverse task order; '
      'Table 5 task 1 = Table 3 task 35.')

# 4. contiguous-stream search for Table 3 setup costs (positive control: Table 2 robot r1)
N = 2_000_000
u = np.random.RandomState(5489).random_sample(N)


def search(x, stride, nvals=6):
    """Start positions s where (x_k - x_0)/(x_1 - x_0) = (u[s+k*stride] - u[s])/(u[s+stride] - u[s]) for k=2..5,
    i.e. x is an affine image a + b*u of draws spaced by `stride`."""
    x = np.asarray(x[:nvals], float)
    m = N - stride * nvals
    U = [u[k * stride:k * stride + m] for k in range(nvals)]
    ok = np.ones(m, bool)
    with np.errstate(all='ignore'):
        for k in range(2, nvals):
            r = (x[k] - x[0]) / (x[1] - x[0])
            rr = (U[k] - U[0]) / (U[1] - U[0])
            ok &= np.abs(rr - r) < 2e-3 * max(1.0, abs(r))
    return np.nonzero(ok)[0]


print('4. affine search over the first %d draws of RandomState(5489) (strides 1, 2, 5, 10):' % N)
print('   positive control, Table 2 r1 setup cost: start positions', search(T2[:, 2], 1).tolist())
for k in range(5):
    col = T3[:, 2 + 2 * k]
    hits = {s: search(col, s).tolist() for s in (1, 2, 5, 10)}
    print('   Table 3 r%d setup cost: %s' % (k + 1, 'no match' if not any(hits.values()) else hits))

# 5. correlation scan for the Table 2 task times
from numpy.lib.stride_tricks import sliding_window_view as sw
y = np.concatenate([time2[:, k] for k in range(3)])
W = sw(u[:200000], 30)
c = ((W - W.mean(1, keepdims=True)) / W.std(1, keepdims=True)) @ ((y - y.mean()) / y.std()) / 30
j = int(np.argmax(np.abs(c)))
print('5. Table 2 task times (30 integers, column order r1, r2, r3) against every 30-draw window of the first '
      '200,000 draws: largest |correlation| %.2f at position %d (a linear map of a window would give 1.00; '
      'the setup-cost columns give 1.00 at position 3949)' % (abs(c[j]), j))

# 6. the paper's own counts (Tables 11, 12 against the abstract)
for name, text in (('table11_pareto_comparison_case1.csv', 'abstract: 42 of 47 lower total cost, 16 of 47 fewer workstations'),
                   ('table12_pareto_comparison_case2.csv', 'abstract: 108 of 112 lower total cost, 66 of 112 fewer workstations')):
    _, T = read(name)
    print('6. %s: %d rows; NSGA-mCAP total cost lower in %d, equal in %d; fewer workstations in %d   [%s]' % (
        name.split('_')[0], len(T), int(np.sum(T[:, 3] < T[:, 1])), int(np.sum(T[:, 3] == T[:, 1])),
        int(np.sum(T[:, 4] < T[:, 2])), text))
