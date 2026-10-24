__all__ = ['run_all']

# for importing from parent directory
import sys
from os.path import join, dirname, abspath
sys.path.insert(1, join(sys.path[0], '..'))

global TDIR 
TDIR = dirname(abspath(__file__))

# actual imports
import core
from core import *
from floydwarshall import *
import parsing



#
def test_no_reconstruction_linear() -> None:
    G = parsing.from_file(join(TDIR,'small_test.graph'))
    show(G)
    MC = parsing.from_text('''
        A A 0
        A B 0.5
        A C 1
        A D 1.3
        A E 1.4
        A F 1.6
        A UC_A infinity
        A UC_B infinity
        B B 0
        B C 0.5
        B D 0.8
        B E 0.9
        B F 1.1
        B UC_A infinity
        B UC_B infinity
        C C 0
        C D 0.3
        C E 0.4
        C F 0.6
        C UC_A infinity
        C UC_B infinity
        D D 0
        D E 0.1
        D F 0.3
        D UC_A infinity
        D UC_B infinity
        E E 0
        E F 0.2
        E UC_A infinity
        E UC_B infinity
        F F 0
        F UC_A infinity
        F UC_B infinity
        UC_A UC_A 0
        UC_A UC_B 0.7
        UC_B UC_B 0
    ''')
    M = floyd_warshall_no_reconstruction_linear(G)
    print(M)
    show(M)
    assert(core.compare_weighted_graphs(M, MC))
def test_lary_star(hands: int, length: int) -> None:
    G: WeightedGraph = {}
    for h in range(1, hands+1):
        assign(G, "O", f"{h} 1", 1)
    for l in range(2, length+1):
        for h in range(1, hands+1):
            assign(G, f"{h} {l-1}", f"{h} {l}", 1)
    print(f"G: {G}")
    M = floyd_warshall_no_reconstruction_linear(G)
    for l1 in range(1, length+1):
        for l2 in range(1, length+1):
            for h1 in range(1, hands+1):
                for h2 in range(1, hands+1):
                    correct = abs(l1 - l2) if h1 == h2 else l1 + l2
                    v: float = access(M, f"{h1} {l1}", f"{h2} {l2}")
                    print(correct, v, (h1, l1), (h2, l2))
                    assert(v==correct)    
def run_all() -> None:
    test_no_reconstruction_linear()
    #test_lary_star(7, 2)
    print(f"Tests from {__file__} passed.")

#
if __name__ == '__main__':
    run_all()