import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np
import src.audit.sasrec as sasrec

class _Arr:
    def __init__(self, a):
        self.a = a
    def to(self, dev):
        return self.a

class _Torch:
    @staticmethod
    def from_numpy(a):
        return _Arr(a)

seqs = {1: np.array([3, 7, 11, 12, 20]), 2: np.array([5, 6, 9])}
ds = sasrec.SeqData(seqs)
x, y = ds.batch([0, 1], _Torch, 'cpu')
print('x1', x[0].tolist())
print('y1', y[0].tolist())
print('x2', x[1].tolist())
print('y2', y[1].tolist())
print('MATCH y1 == x1[j+1]-1:', all(y[0][j] == x[0][j + 1] - 1 for j in range(5)))
print('MATCH y2 == x2[j+1]-1:', all(y[1][j] == x[1][j + 1] - 1 for j in range(3, 6)))
print('pad col y == -1:', bool(np.all(y[:, -1] == -1)))
