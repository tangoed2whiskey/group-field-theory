"""Enumerate all non-isomorphic 4-regular multigraphs on n vertices (no self-loops)."""

from itertools import permutations


def enumerate_4regular(n):
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    npairs = len(pairs)

    # For each vertex, which pair indices involve it?
    vertex_pairs = {
        v: [k for k, (i, j) in enumerate(pairs) if v in (i, j)] for v in range(n)
    }

    results = []
    mult = [0] * npairs
    deg = [0] * n

    def solve(idx):
        if idx == npairs:
            if all(d == 4 for d in deg):
                results.append(tuple(mult))
            return

        i, j = pairs[idx]
        rem_i = 4 - deg[i]
        rem_j = 4 - deg[j]

        fut_i = sum(1 for k in vertex_pairs[i] if k > idx)
        fut_j = sum(1 for k in vertex_pairs[j] if k > idx)

        max_m = min(rem_i, rem_j)
        min_m = max(0, rem_i - 4 * fut_i, rem_j - 4 * fut_j)

        for m in range(min_m, max_m + 1):
            mult[idx] = m
            deg[i] += m
            deg[j] += m

            feasible = True
            for v in range(n):
                rv = 4 - deg[v]
                fv = sum(1 for k in vertex_pairs[v] if k > idx)
                if rv < 0 or rv > 4 * fv:
                    feasible = False
                    break

            if feasible:
                solve(idx + 1)

            deg[i] -= m
            deg[j] -= m
            mult[idx] = 0

    solve(0)

    # Deduplicate by S_n isomorphism
    pair_index = {p: k for k, p in enumerate(pairs)}
    seen = set()
    unique = []

    for sol in results:
        best = None
        for perm in permutations(range(n)):
            form = []
            for i in range(n):
                for j in range(i + 1, n):
                    a, b = (
                        (perm[i], perm[j]) if perm[i] < perm[j] else (perm[j], perm[i])
                    )
                    form.append(sol[pair_index[(a, b)]])
            form = tuple(form)
            if best is None or form < best:
                best = form
        if best not in seen:
            seen.add(best)
            unique.append((sol, pairs))

    return unique


for n in [2, 3, 4, 5]:
    graphs = enumerate_4regular(n)
    print(f"\nn = {n}: {len(graphs)} non-isomorphic 4-regular multigraphs")
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    for k, (sol, _) in enumerate(graphs):
        edge_desc = ", ".join(
            f"{pairs[i]}:{sol[i]}" for i in range(len(pairs)) if sol[i] > 0
        )
        is_simple = all(m <= 1 for m in sol)
        tag = " [SIMPLE]" if is_simple else ""
        print(f"  Graph {k + 1}: {edge_desc}{tag}")
