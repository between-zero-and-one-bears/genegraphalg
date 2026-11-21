# Summary

- "research collaboration"

# Issues
- ~~Implementation of community synthesis (Lancichinetti et al.)~~
    - [ ] ~~Sampling a discrete power law / Pareto distribution with the following requirements:~~   
        - ~~∑x = preset value~~
        - ~~⌊x⌋ ≥ preset value~~
        - ~~⌈x⌉ ≤ preset value~~
        - ~~γ known~~
        - ~~x̅ = preset value~~
    - ~~I already have several implementations with some but not all of these.~~
- Implementation of the MᴇʀɢᴇNᴏᴅᴇꜱSᴜʙꜱᴇᴛ algorithm has been difficult so far. Also, several components of the Leiden algorithm implementation (listed in the file) have to be optimized.
# Progress
## Implementations
### Algorithms
- [X] Greedy incremental clustering
- [X] Dijkstra
- [X] Floyd-Warshall
- [X] Louvain community detection algorithms
- [ ] Leiden community detection algorithms
    - In progress, following the specification of [*From Louvain to Leiden: guaranteeing well-connected communities* (Traag et al., Scientific Reports 2019)](https://arxiv.org/pdf/1810.08473)
### UX
- [ ] Convenient command-line interface
        - such as a .ps1 or .bat or .sh that runs the correct algorithm given that the file is added to PATH. 
        - named a short name for convenience?
- [ ] Porting minor dependencies (e.g. sets) to Perl.
## Testing
### Basic unit testing
- [X] GIC
- [X] DIJ
- [ ] FW
- [ ] LOU
- [ ] LEI
### Test with real-world data
- [ ] GIC
- [ ] DIJ
- [ ] FW
- [ ] LOU
- [ ] LEI
### Robust randomized unit testing
- [ ] GIC
- [ ] DIJ
- [ ] FW
- [ ] Community synthesis (find alternative method or fix sampling)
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

