"""Retrospective four-band search. No cribs, word breaks, or cross-run windows."""
from pathlib import Path
import random
import sys
import numpy as np

from replay import runs, segments, table, text

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lang import lm

scores = lm.load('es-modern', order=4, spaces=False).lp.reshape((26,) * 4)
shifts = np.ogrid[:26, :26, :26, :26]


def index(g, offsets):
    band, pos = divmod((int(g) or 100) - 1, 26)
    return (pos - offsets[band]) % 26


def search(parts):
    total = np.zeros((26,) * 4)
    for groups in parts:
        values = [index(g, shifts) for g in groups]
        for window in zip(values, values[1:], values[2:], values[3:]):
            total += scores[window]
    return total


def fit(label, parts):
    total = search(parts)
    best = tuple(map(int, np.unravel_index(total.argmax(), total.shape)))
    assert np.count_nonzero(total == total.max()) == 1
    gap = total.max() - np.partition(total.ravel(), -2)[-2]
    n = sum(map(len, parts))
    print(label, n, 'groups, unique best of', total.size, best, 'gap/letter', round(float(gap)/n, 4))
    return best


r = runs()
best = fit('Whole text', list(r.values()))
assert best == fit('Opening without personal names', [r[k] for k in ('R2', 'R3', 'R5', 'R6')])
assert best == fit('Opening without place or personal names', [r[k] for k in ('R3', 'R5', 'R6')])
last = [g.rstrip('?') for i, line, row in segments() if line.startswith('3.') for g in row]
assert last == r['R8'][3:] + r['R9']
assert best == fit('Sheet (3)', [r['R8'][3:], r['R9']])
# Mask R9.3. The two letters before it cannot form a four-gram on their own.
assert best == fit('Sheet (3), scored groups after masking', [r['R8'][3:], r['R9'][3:]])
tokens = sum(r.values(), [])
expected = {f'{n%100:02}': chr(97 + index(n, best)) for n in range(1, 101)}
assert expected == table()
for row in text('key.tsv').splitlines()[1:]:
    group, letter, grade, count = row.split('\t')
    assert grade == 'I' and int(count) == tokens.count(group)

# Fit every shuffled message from scratch, respecting the same nine run lengths.
rng = random.Random(20261213)
boundaries = np.cumsum([0] + [len(row) for row in r.values()])
real = search(list(r.values())).max()
controls = []
for _ in range(199):
    rng.shuffle(tokens)
    parts = [tokens[i:j] for i, j in zip(boundaries, boundaries[1:])]
    controls.append(search(parts).max())
n = sum(x >= real for x in controls)
print('Four-band refits matching or beating the original:', n, '/', len(controls),
      'adjusted tail fraction', (n + 1) / (len(controls) + 1))
