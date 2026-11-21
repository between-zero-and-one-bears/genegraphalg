__all__ = ['run_all']

# for importing from parent directory
import sys
from os.path import join, dirname, abspath
sys.path.insert(1, join(sys.path[0], '..'))

global TDIR 
TDIR = dirname(abspath(__file__))

# actual imports
from core import *
import parsing
from communitydetection import *

#

def __complete_disjoint_communities(n: int, m: int) -> tuple[WeightedGraph, dict[int, int]]:
    G = {}
    for c in range(n):
        for v in range(c*m, (c+1)*m):
            for w in range(c*m, v):
                assign(G, v,w, 1.0)
    P = {v:(1+v//m) for v in range(n*m)}
    return (G, P)
...
def test_A() -> None:
    G = parsing.from_file(join(TDIR, 'butter.graph'))
    expected = set([
        fs('LA1', 'LA2', 'LA3', 'LB1', 'LB2', 'LB3'),
        fs('G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'G7', 'G8', 'C')
    ])
    print(louvain(G))
def test_B_general(G: WeightedGraph, P: Mapping[Any, int], threshold: float = 0.05):
    assert(0 <= threshold <= 1)
    R = partition_to_forward_map(louvain(G))
    Rkeys = R.keys()
    Pkeys = P.keys()
    n = len(Rkeys)
    assert(n == len(Pkeys))
    for k in Rkeys:
        assert(k in Pkeys)
    errors = 0
    for k1 in Rkeys:
        for k2 in Rkeys:
            a = R[k1] == R[k2]
            b = P[k1] == P[k2]
            if (a and not(b)) or (b and not(a)):
                errors += 1
    assert((errors / (n*n)) < threshold)
...
def run_all() -> None:
    test_A()
    
    G2, P2 = __complete_disjoint_communities(10, 10)
    test_B_general(G2, P2)
    print(f"Tests from {__file__} passed.")

#
if __name__ == '__main__':
    run_all()