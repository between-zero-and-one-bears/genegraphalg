__all__ = [
    'Any', 'Callable', 'TypeVar', 'Iterable', 'Sequence', 'inf', 'Mapping',
    'WeightedGraph',
    'access', 'assign', 'add_assign', 'pop_edge', 
    'neighbors',  'vertices_set',
    'binary_search',  'intersection', 'asym_difference', 'fs', 
    'MapPartition',
    'invert_map', 'range_of_map', 'partition_to_forward_map',
    
    'show'] # remove for portable v.

# For handling a Python-specific edge case.
import math
# For static typing.
from typing import Any, TYPE_CHECKING, Callable, TypeVar, Iterable, Sequence, Mapping
type WeightedGraph[Vtype] = dict[Vtype, dict[Vtype, float]]
type MapPartition[A] = dict[A, int]

inf = float("infinity")


...
### For WeightedGraph s.
...
# There's no way to natively make symmetric dictionaries in Python, so I just wrote a few small functions.
def access(G: WeightedGraph, Key1: Any, Key2: Any, /, default_to_inf = False) -> float:
    """
    Args:
        G (two-layer dict to float): the graph
        Key1 (Any): Name of a vertex in G.
        Key2 (Any): Name of a vertex in G.
    Returns:
        float: The weight of the edge between Key1 and Key2, if it exists. Defaults to 0.0 or infinity if the edge does not exist, up to the parameter.
    """
    if Key1 > Key2:
        Key1, Key2 = Key2, Key1    
    if Key1 in G.keys():
        if Key2 in G[Key1].keys():
            return G[Key1][Key2]
    return float('infinity') if default_to_inf else 0.0
...
def add_assign(G: WeightedGraph, Key1: Any, Key2: Any, add: float, default: float = 0.0) -> None:
    if Key1 > Key2:
        Key1, Key2 = Key2, Key1
    if Key1 in G.keys():
        if Key2 in G[Key1].keys():
            G[Key1][Key2] += add
        else:
            G[Key1][Key2] = default + add
        ...
    else:
        G[Key1] = {Key2: default + add}
    ...
...
def compare_weighted_graphs(G1: WeightedGraph, G2: WeightedGraph, /, tolerance: float = 0.01) -> bool:
    """
    Checks if two weighted graphs are the same, up to isomorphism with respect to vertex labels.
    Args:
        G₁ (WeightedGraph)
        G₂ (WeightedGraph)
        tolerance (float): Maximum error on any edge before returning False.
    Returns:
        bool: If the set of vertex names V is the same for each, and ∀ v, w ∈ V, (G₁[v w] ≈ G₂[v w]) within the provided tolerance, then return True.
    """
    ns = vertices_set(G1)
    if ns != vertices_set(G2):
        return False
    nl = list(ns)
    for a in range(len(ns)):
        for b in range(a, len(ns)):
            if a==b:
                continue
            if math.isnan(a) or math.isnan(b):
                return False
            if abs(access(G1, nl[a], nl[b]) - access(G2, nl[a], nl[b])) > tolerance:
                return False
    return True
def assign(G: WeightedGraph, Key1: Any, Key2: Any, Value: float) -> None:
    """
    If the edge between Key1 Key2 exists in G, then re-assigns its weight to be Value. If it does not exist, it creates the edge. Does not check that Value is okay for an edge weight in any context.
    Args:
        G (WeightedGraph): A graph.
        Key1 (Any): Name of a vertex in G
        Key2 (Any): Name of another vertex in G
        Value (float): A value to assign to the edge, if it exists.
    """
    if Key1 > Key2:
        Key1, Key2 = Key2, Key1
    if Key1 in G.keys():
        G[Key1][Key2] = Value
    else:
        G[Key1] = {Key2: Value}
def pop_edge(G: WeightedGraph, Key1: Any, Key2: Any) -> float|None:
    """
    Removes the edge between Key1 and Key2 in G, if it exists.
    If Key1 == Key2, will pop the self-edge instead.
    Args:
        G (WeightedGraph): ...
        Key1 (Any): Name of a vertex in G
        Key2 (Any): Name of another vertex in G
    Returns:
        float|None:
            The weight of the edge between Key1 and Key2, if it exists.
            None if it does not exist.
    """
    if Key1 > Key2:
        Key1, Key2 = Key2, Key1
    if Key1 in G.keys():
        if Key2 in G[Key1].keys():
            return G[Key1].pop(Key2)
    return None
def neighbors(G: WeightedGraph, Key1: Any) -> list[Any]:
    """
    Finds all neighbors of Key1 in G. Does not consider the weight of the edge.
    Args:
        G (WeightedGraph): A weighted graph.
        Key1 (Any): The name of a vertex in G.
    Returns:
        list[Any]: All neighbors of Key1 wrt G. Includes Key1 if it has a self-edge.
    """
    neighbors_list: list[Any] = []
    if Key1 in G.keys():
        neighbors_list.extend(G[Key1].keys())
    for Key2 in G.keys():
        if Key1 == Key2:
            continue
        if Key1 in G[Key2].keys():
            neighbors_list.append(Key2)
    return neighbors_list
def vertices_set(G: WeightedGraph) -> set:
    """
    Finds the set of vertices of G.
    Args:
        G (WeightedGraph): A weighted graph.
    Returns:
        set: The set of vertices present in G.
    """
    keys = set()
    for key1 in G.keys():
        keys.add(key1)
        for key2 in G[key1].keys():
            keys.add(key2)
    return keys
...
### Other
...
def binary_search(L: list, V: Any, /, comparison = (lambda x, y: (x < y))) -> int:
    """
    In a list [ L[1], ... L[i-1], L[i], ... L[i] ], finds the value of `i` such that 
        For any k < `i`, comparison(V, L[k]) returns False.
        For any k ≥ `i`, comparison(V, L[k]) returns True.
    Args:
        L (list): A list of values comparable to `V` via the `comparison` operator.
        V (Any): A value comparable to the elements of `L`.
        comparison (function, optional): A full-ordering for `set(L)+{V}`. Defaults to `((x, y) ↦ (x < y))` using Python's default `<` operator.
    Returns:
        int: The index `i` described above.
    """
    # L: 
    # V: a value comparable to the elements of L
    # comparison: a comparison operator, defaulting to < .
    #--> index I to insert V (pushing elements I, I+1, I+2, etc over).
    minspot = 0
    maxspot = len(L) 
    while minspot < maxspot:
        med = (minspot + maxspot) // 2
        if comparison(V, L[med]):
            maxspot = med
        else:
            minspot = med+1
    return minspot
def intersection(L1: Iterable[Any], L2: Iterable[Any]) -> set[Any]:
    out = set()
    for i in L1:
        if i in L2:
            out.add(i)
    return out
def asym_difference(L1: Iterable[Any], L2: Iterable[Any]) -> set[Any]:
    out = set()
    for i in L1:
        if not i in L2:
            out.add(i)
    return out
def fs(*args: Any) -> frozenset[Any]:
    """
    Args:
        *args (*list[Any]): a, b, c, ...
    Returns:
        frozenset[Any]: {a, b, c, ...} as an immutable set. 
    """
    s = set()
    for item in args:
        s.add(item)
    return frozenset(s)
def partition_to_forward_map(P: set[frozenset[Any]]) -> Mapping[Any, int]:
    M = {}
    i=0
    for p in P:
        i+=1
        for e in p:
            M[e]=i
    return M
def invert_map(M: Mapping[Any, Any]) -> Mapping[Any, Iterable[Any]]:
    """
    Invert a mapping, accounting for the possibility of it being many-to-one.
    Args:
        Mapping[A, B]

    Returns:
        Mapping[B, Iterable[A]]
    """
    I: dict[Any, set[Any]] = {}
    E: set[Any] = set()
    for k in M.keys():
        e = M[k]
        if e in E:
            I[e].add(k)
        else:
            E.add(e)
            I[e] = {k}
    IM: dict[Any, frozenset[Any]] = {}
    for k in I.keys():
        IM[k] = frozenset(I[k])
    return IM
def deinvert_map(IM: Mapping[Any, Iterable[Any]]):# -> Mapping[Any, Any]:
    """
    Invert a named partition. Assumes no partition shares elements.

    Args:
        IM (Mapping[Any, Iterable[Any]]): The result of invert_map .

    Returns:
        Mapping[Any, Any]: Original map, before inversion was applied.
    """
    M = {}
    for N in IM.keys():
        for e in IM[N]:
            M[e] = N
    return M
    ...
def range_of_map(M: Mapping[Any, Any]) -> set[Any]:
    """
    Args:
        D (Mapping[TypeA, TypeB]): A mapping from a set A to a set B.
    Returns:
        set[TypeB]:
            The set of all elements that may result from the map, { M(e) | e ∈ A }.
    """
    V: set[Any] = set()
    for key in M.keys():
        V.add(M[key])
    return V
...
# NOT PORTABLE, ONLY FOR DEBUGGING
...
import networkx
import matplotlib.pyplot
def show(G: WeightedGraph):
    """
    The idea is that it renders a visualization of the graph G. Finicky in my experience.
    Args:
        G (WeightedGraph): The graph to display.
    """
    Gn: networkx.Graph = networkx.Graph()
    for v1 in G.keys():
        for v2 in G[v1].keys():
            Gn.add_edge(v1, v2)
    networkx.draw(Gn)
    matplotlib.pyplot.show() 
   # import math
    #print(math.factorial(170000000))