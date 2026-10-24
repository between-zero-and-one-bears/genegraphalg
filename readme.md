# Summary

- "research collaboration"

# Issues
- Implementation of community synthesis (Lancichinetti et al.)   
    - [ ] Sampling a discrete power law / Pareto distribution with the following requirements:   
        -∑x = preset value
        - ⌊x⌋ ≥ preset value
        - ⌈x⌉ ≤ preset value
        - γ known
        - x̅ = preset value
    - I already have several implementations with some but not all of these.
# Progress
## Implementations
- [X] Greedy incremental clustering
- [X] Dijkstra
- [X] Floyd-Warshall
- [X] Louvain community detection algorithms
- [ ] Leiden community detection algorithms
## Testing
### Basic unit testing
- [X] GIC
- [X] DIJ
- [ ] FW
- [ ] LOU
- [ ] LEI
### Robust randomized unit testing
- [ ] GIC
- [ ] DIJ
- [ ] FW
- [ ] Community synthesis
    - [ ] LOU
    - [ ] LEI
## Optimization
- [ ] GIC
- [ ] DIJ
- [ ] FW
- [ ] LOU
- [ ] LEI
## Cleanup
- [ ] Remove use of `Any` type.
- [ ] Remove python-specific features.
    - [ ] Tuples
    - [ ] Sets
- [ ] Strictly statically type with `mypy`.
- [ ] Remove dead code.

# Porting
## `map` & `for_each`
`map` and `for_each` take two arguments:   
    `f`: a callable function which takes one argument and produces one argument.   
    `L`: a list of items of length `n`.   
`for_each` produces a list `P` such that ∀`i` ∈ [0...n-1], `P[i] = f(L[i])` .   
`map` evaluates lazily, only doing computation when that element is actually called. Probably, I used it when I forgot `for_each` existed.   
##

