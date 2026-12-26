# Ten block designs with block size nine

Christopher Nelson · Multitude Observatory - Multipass AI LLC · [ORCID](https://orcid.org/0009-0008-1359-2574)

These files give finite constructions for ten entries in Table 3.13 of R. Julian R. Abel and Malcolm Greig, “BIBDs with Small Block Size,” *Handbook of Combinatorial Designs*, second edition (2007), [p. 74](https://api.pageplace.de/preview/DT0400.9781420010541_A25103714/preview-9781420010541_A25103714.pdf#page=101). They establish existence. They make no claim about priority, uniqueness or resolvability. The other five entries in that printed table are outside this collection.

A block is a nine-element subset of the points. Every unordered pair of distinct points must belong to exactly λ blocks, counting repeated blocks with their multiplicities. Each point then occurs in r = λ(v−1)/8 blocks, and the total number of blocks is b = vr/9. A simple design has no repeated block.

| Points v | λ | Blocks b | Blocks per point r | Blocks occurring twice |
|---:|---:|---:|---:|---:|
| [177](design177.json) | 3 | 1,298 | 66 | 0 |
| [189](design189.json) | 2 | 987 | 47 | 0 |
| [213](design213.json) | 6 | 3,763 | 159 | 0 |
| [253](design253.json) | 2 | 1,771 | 63 | 1 |
| [315](design315.json) | 4 | 5,495 | 157 | 0 |
| [385](design385.json) | 3 | 6,160 | 144 | 0 |
| [505](design505.json) | 2 | 7,070 | 126 | 63 |
| [837](design837.json) | 2 | 19,437 | 209 | 0 |
| [1,197](design1197.json) | 2 | 39,767 | 299 | 133 |
| [1,837](design1837.json) | 2 | 93,687 | 459 | 0 |

Every other block in each collection occurs once.

## Verify and export

Use Python 3.9 or later. The verifier needs only the standard library. Running the first command checks all ten designs. The second checks two sizes and writes their full block lists into the specified directory, replacing files of the same names.

```sh
python -I -S verify.py
python -I -S verify.py 253 837 --export blocks
```

Each exported line contains nine different integers in ascending order, separated by spaces. Points are numbered from 0 to v−1. Repeated lines count separately.

## Read a certificate

Each JSON file either gives one part directly or contains a `parts` array. In each part, `gens` lists permutations and `base` lists entries of the form `[multiplicity, seed]`. The image of point i under permutation g is `g[i]`.

1. Start a new set with the unordered seed. For each block added to the set, apply every generator to its points and insert each resulting block into that set. Continue until no new block appears. With no generators this gives just the seed.
2. Add each member of that set to the design with the indicated multiplicity. Repeat separately for every entry of every part. Preserve multiplicities when combining entries.
3. Check each block, count the blocks containing each point and count all 36 unordered pairs in every block occurrence. Compare every pair count with λ, including pairs with count zero.

Closure terminates because the set of nine-element subsets is finite. Since each generator is a permutation of a finite set, positive powers include its inverse. The set in step 1 therefore equals the full orbit. The resulting blocks and the pair counts suffice to check existence independently of the search method.

## Two short recipes

For 253 points write a finite point as 61a + x, with a modulo 4 and x modulo 61. There are nine extra points, numbered 244 through 252. On finite points the generators are

- (a, x) → (a + 1, 11x)
- (a, x) → (a, x + 1)
- (a, x) → (a, 13x).

The first generator interchanges 247, 248, 249 with 250, 251, 252 respectively, fixing the other extra points. The second fixes all nine. The third cycles each consecutive triple starting at 244, 247 and 250. The six seeds in the file have orbit sizes 244, 244, 732, 183, 366 and 1. Only the last seed, the nine extra points, has multiplicity two.

For 837 points the number a + 3b + 9c + 27x represents a triple (a,b,c) modulo 3 and a coordinate x modulo 31. Multiply triples by the rule

```text
(a,b,c) (d,e,f) = (a+d, b+e, c+f+ae−bd).
```

Use left multiplication by (1,0,0) and (0,1,0), the map (a,b,c) → (b,a,−c), translation x → x+1, and multiplication x → 2x. Each map fixes coordinates it does not mention. The first seed develops into the cosets of the two planes a=0 and b=0 at each x. Three further seeds each combine four points at x=0 with a five-element orbit of doubling. The last two seeds have full orbits. The sizes are 186, 837, 837, 837, 8370 and 8370.

## Provenance

Multitude used AI systems from the GPT, Gemini and Claude families for construction searches and verification. The certificates and the verifier run offline without an AI system or a GPU.
