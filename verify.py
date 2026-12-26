"""Expand the ten certificates and count every pair. Python 3.9+, standard library."""

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

# v -> (pair count, replication, number of blocks, number of doubled blocks)
CASES = {
    177: (3, 66, 1298, 0),
    189: (2, 47, 987, 0),
    213: (6, 159, 3763, 0),
    253: (2, 63, 1771, 1),
    315: (4, 157, 5495, 0),
    385: (3, 144, 6160, 0),
    505: (2, 126, 7070, 63),
    837: (2, 209, 19437, 0),
    1197: (2, 299, 39767, 133),
    1837: (2, 459, 93687, 0),
}


def labels(row, n, v):
    if (type(row) is not list or len(row) != n
            or any(type(x) is not int or not 0 <= x < v for x in row)
            or len(set(row)) != n):
        raise ValueError(f"expected {n} distinct integers in [0,{v})")


def expand(v, data):
    lam, _, total, _ = CASES[v]
    for key, expected in [('v', v), ('k', 9), ('lam', lam), ('lambda', lam)]:
        if key in data and (type(data[key]) is not int or data[key] != expected):
            raise ValueError(f"incorrect {key}")
    if 'parts' in data and ('gens' in data or 'base' in data):
        raise ValueError("ambiguous development")
    blocks = []
    for part in data.get('parts', [data]):
        gens = part['gens']
        for g in gens:
            labels(g, v, v)
        for multiplicity, seed in part['base']:
            labels(seed, 9, v)
            if type(multiplicity) is not int or not 1 <= multiplicity <= lam:
                raise ValueError("invalid multiplicity")
            # Each orbit is a set. Keep separate occurrences across seeds.
            todo = [tuple(sorted(seed))]
            seen = set(todo)
            for block in todo:
                blocks.extend([block] * multiplicity)
                if len(blocks) > total:
                    raise ValueError("too many blocks")
                for g in gens:
                    image = tuple(sorted(g[x] for x in block))
                    if image not in seen:
                        seen.add(image)
                        todo.append(image)
    return blocks


def check(v, blocks):
    lam, r, total, doubles = CASES[v]
    if len(blocks) != total:
        raise ValueError(f"found {len(blocks)} blocks, expected {total}")
    degree = [0] * v
    pairs = [bytearray(v) for _ in range(v)]
    for block in blocks:
        labels(list(block), 9, v)
        if tuple(sorted(block)) != block:
            raise ValueError("expected a sorted tuple")
        for i in block:
            degree[i] += 1
        for i, j in combinations(block, 2):
            pairs[i][j] += 1
    for i in range(v):
        if degree[i] != r:
            raise ValueError(f"point {i} occurs {degree[i]} times, expected {r}")
        for j in range(i + 1, v):
            if pairs[i][j] != lam:
                raise ValueError(f"pair {i},{j} occurs {pairs[i][j]} times, expected {lam}")
    histogram = Counter(Counter(blocks).values())
    expected = {1: total - 2*doubles}
    if doubles:
        expected[2] = doubles
    if histogram != expected:
        raise ValueError(f"unexpected multiplicities {histogram}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders", type=int, nargs="*", help="point counts (default all)")
    parser.add_argument("--export", type=Path, help="directory for expanded block lists")
    args = parser.parse_args()
    for v in args.orders or CASES:
        if v not in CASES:
            parser.error(f"unknown order {v}")
        path = Path(__file__).with_name(f"design{v}.json")
        blocks = expand(v, json.loads(path.read_bytes()))
        check(v, blocks)
        lam, r, total, doubles = CASES[v]
        print(f"PASS 2-({v},9,{lam})   b={total}   r={r}   "
              f"pairs={v*(v-1)//2}   doubled={doubles}")
        if args.export:
            args.export.mkdir(exist_ok=True, parents=True)
            with (args.export / f"{v}.txt").open("w", encoding="ascii", newline="\n") as f:
                for b in sorted(blocks):
                    print(*b, file=f)


if __name__ == "__main__":
    main()
