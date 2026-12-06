# Louvain community detection method
#  https://en.wikipedia.org/wiki/Louvain_method
#
__all__ = ['get_modularity', 'louvain', ]

from typing import Mapping
from core import *
import random
type InverseMapPartition[ElementType] = Mapping[int, Sequence[ElementType]]

def get_modularities(G: WeightedGraph, communities: Iterable[Iterable[Any]]) -> list[float]:
    m = 0.0
    for key1 in G.keys():
        for key2 in G[key1].keys():
            m += G[key1][key2]
        ...
    modularities = []
    for C in communities:
        sum_internal = 0.0
        sum_overall = 0.0
        for n1 in C:
            for n2 in C:
                sum_internal += access(G, n1, n2)
            for n2 in neighbors(G, n2):
                sum_overall += access(G, n1, n2)
            ...
        modularity = (sum_internal / (2*m)) - (sum_overall / (2*m))**2
        modularities.append(modularity)
    return modularities
...
def get_modularity(G: WeightedGraph, C: Mapping[Any, Any]) -> float:
    """
    Finds the modularity of G given C, a measure of the appropriateness of a partition C over G. From wikipedia:
    "Modularity is the fraction of the edges that fall within the given groups minus the expected fraction if edges were distributed at random."
    Args:
        G (WeightedGraph): A weighted graph.
        C (Mapping[Any, Any]): A representation of a partition over G's vertices, mapping vertices to the names of the groups they belong to.
    Returns:
        float: The modularity, in the range [-0.5 ... 1].
    """
    m = 0.0
    for key1 in G.keys():
        for key2 in G[key1].keys():
            m += G[key1][key2]
        ...
    vl = list(vertices_set(G))
    k = dict()
    for v in vl:
        k[v] = sum([access(G, v, w) for w in neighbors(G, v)])
    modularity = 0.0
    for i in vl:
        for j in vl:
            if C[i] == C[j]:
                modularity += access(G, i, j) - (k[i]*k[j])/(2*m)
            ...
        ...
    modularity /= (2*m)
    return modularity
...
def louvain(G: WeightedGraph) -> set[frozenset[Any]]:
    """
    Louvain community detection algorithm.

    Args:
        G (WeightedGraph): The graph to partition.

    Returns:
        frozenset[frozenset[Any]]: A partition of the graph's vertices.
    """
    
    ...
    # def phase_1(G: WeightedGraph, C: dict[Any, int], nl: list[int]) -> tuple[dict[Any, int], float]:
    #     # results in a new partition C
    #     old_modularity = get_modularity(G, C)
    #     for n in nl:
    #         old_c = C[n]
    #         alt_c = set()
    #         for b in neighbors(G, n):
    #             alt_c.add(C[b])
    #         alt = {}
    #         found = False
    #         for c in alt_c:
    #             C[n] = c
    #             new_modularity = get_modularity(G, C)
    #             if new_modularity - old_modularity > 0:
    #                 alt[new_modularity] = c
    #                 found = True
    #         if found:
    #             new_modularity  = max(alt.keys())
    #             C[n] = alt[new_modularity]
    #             old_modularity = new_modularity
    #         else:
    #             C[n] = old_c
    #     return (C, old_modularity)
    
    def phase_1(CG: WeightedGraph, C: dict[Any, int], nl: list[int], old_modularity: float) -> tuple[dict[Any, int], dict[int, int], float]:
        """

        Args:
            CG (WeightedGraph): graph of communities & their relatedness
            C (dict[Any, int]): mapping from real nodes to communities
            nl (list[int]): list of real nodes
            old_modularity (float): modularity before (given to reduce wasted calculations)

        Returns:
            tuple[dict[Any, int], float]: 
            (
                new real mapping from nodes to communities,
                fake mapping from previous-iteration communities to new-iteration communities,
                new modularity
            )
        """
        cl = set(vertices_set(CG))
        false_map = {c:c for c in cl}
        for n in cl:
            alt_c: set[int] = set()
            for b in neighbors(CG, n):
                alt_c.add(false_map[b])
            alt: dict[float, int] = {}
            found = False
            for b in alt_c:
                false_map[n] = b
                new_modularity = get_modularity(CG, false_map)
                if new_modularity - old_modularity > 0:
                    alt[new_modularity] = b
                    found = True
                ...
            ...
            if found:
                new_modularity = max(alt.keys())
                false_map[n] = alt[new_modularity]
                old_modularity = new_modularity
                for r_n in nl:
                    if C[r_n] == n:
                        C[r_n] = false_map[n]
                    ...
                ...
            else:
                false_map[n] = n
            ...
        ...
        return (C, false_map, new_modularity) 
    ...
    
    def phase_2(G: WeightedGraph, C: dict[Any, int]) -> WeightedGraph:
        # the names of the nodes of the output are the names of the communities they represent.
        Gn: WeightedGraph = {}
        nl = list(C.keys())
        N: int = len(nl)
        for i in range(N):
            for  b in nl[i:]:
                a = nl[i]
                to_add = access(G, a, b)
                old_v = access(Gn, C[a], C[b])
                assign(Gn, C[a], C[b], to_add + old_v)
            ...
        ...
        return Gn
    ...
    nl = list(vertices_set(G))
    C: dict[Any, int] = {}
    i = 0
    for n in nl:
        C[n] = i
        i += 1
    ...
    modularity = get_modularity(G, C)
    G_communities = phase_2(G, C)
    while True:
        C, false_mapping, new_modularity = phase_1(G_communities, C, nl, modularity)
        #print(f"modularity: {modularity}")
        #print(f"G_communities: {G_communities}")
        #print(f"C: {C}")
        if new_modularity <= modularity:
            break 
        ...
        G_communities = phase_2(G_communities, false_mapping)
    
    return range_of_map(invert_map(C))
...

# *** #

# TODO for optimizing Leiden implementation:
# [ ] keep track of recursive sizes of vertices representing aggregated communities (will optimized CPM and MergeNodesSubset); maybe pre-collapse all non-current MapPartitions ?
# [ ] calculate CPM with deltas rather than from scratch, since changes are always one vertex in size.
# [ ] keep hold of the inverse of the current partition, so that it does not need to be recalculated every time its use is necessary ?
...
def __leiden_ConstantPottsModel(G: WeightedGraph, P: MapPartition, IPS: list[InverseMapPartition], y: float) -> float:
    """
    The Constant Potts Model [https://arxiv.org/pdf/1810.08473#cite.Traag2011] is an alternative quality function, like modularity, for the appropriateness of a partition over a graph. From the authors of the Leiden paper I used: "In particular, unlike modularity, CPM does not suffer from the
problem of the resolution limit" (i.e., Modularity is unable to see small but well-defined communities).
    Args:
        G (WeightedGraph): The (possibly aggregate) graph.
        P (MapPartition): The partition to inspect.
        IPS (list[InverseMapPartition]): A sequence of inverted partitions, from communities t0 their elements. It is the list of inversions of all previous community-groupings in the Leiden algorithm between aggregations, not including the one being tested. Used to find total real size of each community. In the same order as the forward map partition. 
        y (float): FIND OUT WHAT THIS PARAMETER IS

    Returns:
        float: _description_
    """
    P_inv = invert_map(P)
    
    cpm = 0.0
    for c in P_inv.keys():
        sum_of_edges = 0.0
        for v in P_inv[c]:
            for w in P_inv[c]:
                if v < w: # So we don't double-count.
                    sum_of_edges += G[v][w]
                ...
            ...
        # finding recursive size is next.
        invest: list = [c]
        for i in range(0, len(IPS), -1):
            invest_temp = []
            for e in invest:
                invest_temp.extend(list(IPS[i][e]))
            invest = invest_temp
        n = len(invest)
        y_sub = y * (n * n // 2)
        cpm += sum_of_edges - y_sub
    return cpm
...
def leiden(G: WeightedGraph, y:float = 1/7) -> MapPartition:
    """_summary_

    Args:
        G (WeightedGraph): _description_
        y (float, optional): Resolution parameter. Defaults to 1/7.

    Returns:
        MapPartition: _description_
    """
    # Refer to [[https://arxiv.org/pdf/1810.08473]],  page 15.
    done = False
    
    PastPartition: MapPartition = __leiden_SingletonPartition(vertices_set(G))
    CurrentPartition: MapPartition = PastPartition 
    InversePastPartition = invert_map(PastPartition)
    
    #PastPartitions: list[MapPartition] = []
    #InvPastPartitions: list[InverseMapPartition] = []
    # Tier 0: original vertices / singleton partitions
    while not done:
        CurrentPartition = __leiden_MoveNodesFast(G=G, P=CurrentPartition, IPP=InversePastPartition, y=y) # Tier k ↦ Tier k+1 communities
        done = len(range_of_map(CurrentPartition)) == len(vertices_set(G))
        if not done:
            P_refined = __leiden_RefinePartition(G=G, P=CurrentPartition, RS=RS, y=y) 
            G = __leiden_AggregateGraph(G, P_refined)
        __leiden_pair_flatten(PastPartition, CurrentPartition)
        InversePastPartition = invert_map(PastPartition)
        RS = {c: len(InversePastPartition[c]) for c in InversePastPartition.keys()} #type:ignore
        
        #PastPartitions.append(P_refined)
        #InvPastPartitions.append(invert_map(P_refined))
    
    
    return {} # temp
...
def __leiden_pair_flatten(P1: MapPartition, P2: MapPartition) -> MapPartition:
    """
    
    Args:
        P1 (MapPartition): _description_
        P2 (MapPartition): _description_

    Returns:
        MapPartition: Result[u] = P2[P1[u]]
    """
    Result: MapPartition = {}
    for u in P1.keys():
        Result[u] = P2[P1[u]]
    return Result
def __leiden_FlattenPartitionSequence(PS: list[MapPartition]) -> MapPartition:
    """
    Flattens a partition hierarchy. The last partition in the list maps to the final communities.
    Result[v] = P(n) [P(n-1) [ ... [ P(2) [ P(1) [v] ] ] ...] ]
    where len(PS) = n and P(k) = PS[k-1]
    Args:
        PS (list[MapPartition]): The sequence

    Returns:
        MapPartition: _description_
    """
    
    ...
    while len(PS) > 1:
        # Implementation 1:
        P2 = PS.pop(-1) # Remove the last element of the list and store it
        PS[-1] = __leiden_pair_flatten(PS[-1], P2) # Add popped to new last element
    return PS[0]
...

...
def __leiden_MoveNodesFast(G: WeightedGraph, P: MapPartition, IPS: list[InverseMapPartition], y: float) -> MapPartition:
    """
    Improves an existing partition.
    Args:
        G (WeightedGraph): _description_
        P (dict[Any, int]): _description_
        quality (Callable): A function to determine the quality of a partition.
        IPS (list[InverseMapPartition]): A sequence of inverted partitions, from communities t0 their elements. Passed through to the Constant Potts Model.
        y (float): UNKNOWN. Passed through to the Constant Potts Model.
    Returns:
        dict[Any, int]: _description_
    """
    Queue = list(vertices_set(G))
    RangeP = range_of_map(P)
    random.shuffle(Queue)
    while len(Queue) != 0:
        v = Queue.pop(0) 
        old_quality = __leiden_ConstantPottsModel(G, P, IPS, y)
        old_community = P[v]
        options = []
        for c in RangeP:
            if c != old_community:
                P[v] = c
                options.append((c, __leiden_ConstantPottsModel(G, P, IPS, y)))
            ...
        ...
        options.append((old_community, old_quality))
        best = (-1, -inf)
        for option in options:
            if option[1] > best[1]:
                best=option
            ...
        ...
        P[v] = best[0]
        if best[0] != old_community:
            for neighbor in neighbors(G, v):
                Queue.append(neighbor)
                # This should not cause a loop, because a neighbor can either move into the same partition or refuse to, in which case it will stop that branch.
                # Maybe condition this on `neighbor` not being in the queue? (Not as in "has it already been visited", but at this point in the program. Revisiting nodes is an important part of this.)
            ...
        ...
    ...
    return P
...
def __leiden_RefinePartition[V](G: WeightedGraph[V], P: MapPartition[V],  RS: dict[V, int], y: float) -> MapPartition[int]: 
    P_refined = __leiden_SingletonPartition(vertices_set(G))
    P_inv = invert_map(P)
    for c in P_inv.keys():
        P_refined = __leiden_MergeNodesSubset(G, P_refined, P_inv[c], RS=RS, y=y)
    return P_refined
...
def __leiden_MergeNodesSubset[V](G: WeightedGraph[V], P: MapPartition[V], S: Iterable[V], RS: dict[V, int], y: float,) -> MapPartition:
    """
    Moves vertices in singleton partitions to a random well-connected partitition, but only if they are in fact well-connected. Essentially, cleans up the graph a bit.
    Args:
        G (WeightedGraph): _description_
        P (MapPartition): _description_
        S (Iterable): _description_
        RS (dict): vertex V ↦ recursive size / total size of the community V represents.
        y (float): Resolution parameter.

    Returns:
        MapPartition: _description_
    """ # I am VERY unsure how to implement this function. I am also not sure whether 'well-connected' means 'well-connected __to the relevant singleton partitition__', but I would imagine yes, since Leiden ensures final communities are connected.
    # note: E(C, D) is the sum of edges between C and D.
    sizeS = sum([RS[v] for v in S])
    well_connected_vertices = [
        v for v in S if sum([
            access(G, v, w) for w in S if v != w
        ]) >= y * RS[v] * (sizeS - RS[v])
    ]
    for v in well_connected_vertices:
        # find out if it's in a singleton community
        if v in SOME_SINGLETON_COMMUNITY:
            well_connected_communities: list[int] = []
            probability_threshholds: list[float] = [] # last is 1, non-decreasing. Should match with length of 'well_connected_communities'.
            # find the connectedness of communities:
            E : dict[int, float]  = {}
            

        
    
    #TEMPORARY
    return # type:ignore
    
    
    #  A set of nodes S ⊆ C ∈ P is "γ-connected" if it is a singleton set or if S can be  ???
    # I'm unsure where they define γ.
...
def __leiden_AggregateGraph(G: WeightedGraph, P: MapPartition) -> WeightedGraph: 
    """
    Creates a new "aggregate graph" from the names of the communities of the base graph, G. The weight of the edge between some vertices c and d in the aggregate graph is the sum of the weights of edges between vertices in c and d in the base graph.
    Args:
        G (WeightedGraph): The base graph
        P (MapPartition): The partition.

    Returns:
        WeightedGraph: G_agg[c][d] = ∑{v∈c} (∑{w∈d} (G[v][w]))
    """
    #V = range_of_map(P)
    G_agg = {}
    for u in G.keys():
        for w in G[u].keys():
            add_assign(G_agg, P[u], P[w], G[u][w])
        ...
        # It does seem this requires that isolated vertices have self-edges, else they essentially get deleted.
    return G_agg
...
def __leiden_SingletonPartition(S: set[Any]) -> MapPartition:
    i = 1
    R = {}
    for e in S:
        R[e] = i
        i += 1
    return R
...