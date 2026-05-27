"""Draw all non-isomorphic 4-regular multigraphs for n=2,3,4,5.
Rows grouped by n. K5 highlighted as the unique simple (simplicial) graph at n=5."""

import matplotlib

matplotlib.use("Agg")
from itertools import permutations

import matplotlib.gridspec as gridspec
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

# Brand colours
BLUE = "#11425A"
RED = "#b92025"
GREEN = "#049669"
LIGHT_BLUE = "#1087c4"
ORANGE = "#f07c1f"
PURPLE = "#6c56a4"
GREY = "#6B7280"
LIGHT_GREY = "#cac7c6"

EDGE_COLOURS = [BLUE, RED, GREEN, ORANGE, PURPLE, LIGHT_BLUE, GREY, LIGHT_GREY]

plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "cm"})


# ============================================================
# Enumeration
# ============================================================


def enumerate_4regular(n):
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    npairs = len(pairs)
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
        rem_i, rem_j = 4 - deg[i], 4 - deg[j]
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

    pair_index = {p: k for k, p in enumerate(pairs)}

    def is_connected(sol):
        adj = {v: set() for v in range(n)}
        for pidx, (i, j) in enumerate(pairs):
            if sol[pidx] > 0:
                adj[i].add(j)
                adj[j].add(i)
        visited = set()
        stack = [0]
        while stack:
            v = stack.pop()
            if v in visited:
                continue
            visited.add(v)
            stack.extend(adj[v] - visited)
        return len(visited) == n

    seen = set()
    unique = []
    for sol in results:
        if not is_connected(sol):
            continue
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
            unique.append(sol)
    return unique, pairs


# ============================================================
# Drawing helpers
# ============================================================


def circle_positions(n, radius=0.80, center=(0, 0)):
    angles = [np.pi / 2 + 2 * np.pi * i / n for i in range(n)]
    return [
        (center[0] + radius * np.cos(a), center[1] + radius * np.sin(a)) for a in angles
    ]


def optimize_layout(n, mult, pairs):
    """Find circular vertex ordering that minimises total edge hop distance (crossings).
    Returns a permutation: perm[position] = original_vertex."""
    pair_index = {p: k for k, p in enumerate(pairs)}
    best_perm = list(range(n))
    best_cost = float("inf")

    # Fix vertex 0 at position 0, permute the rest
    for perm_rest in permutations(range(1, n)):
        perm = [0] + list(perm_rest)
        pos_of = {v: i for i, v in enumerate(perm)}
        cost = 0
        for pidx, (i, j) in enumerate(pairs):
            m = mult[pidx]
            if m > 0:
                d = min(abs(pos_of[i] - pos_of[j]), n - abs(pos_of[i] - pos_of[j]))
                cost += m * d * d  # penalise long edges quadratically
        if cost < best_cost:
            best_cost = cost
            best_perm = list(perm)

    return best_perm


def proper_edge_colouring(n, mult, pairs):
    """Find a minimum proper edge colouring via backtracking.
    Tries increasing numbers of colours starting from Delta (max degree).
    Returns (edges, colours) where edges[i] = (u,v) and colours[i] = colour index."""
    edges = []
    for pidx, (i, j) in enumerate(pairs):
        for _ in range(mult[pidx]):
            edges.append((i, j))
    num_edges = len(edges)

    vertex_edges = {v: [] for v in range(n)}
    for eidx, (i, j) in enumerate(edges):
        vertex_edges[i].append(eidx)
        vertex_edges[j].append(eidx)

    delta = max(len(vertex_edges[v]) for v in range(n))

    def try_colouring(num_colours):
        colours = [-1] * num_edges

        def backtrack(eidx):
            if eidx == num_edges:
                return True
            i, j = edges[eidx]
            used = {colours[e] for e in vertex_edges[i] if colours[e] >= 0}
            used |= {colours[e] for e in vertex_edges[j] if colours[e] >= 0}
            for c in range(num_colours):
                if c not in used:
                    colours[eidx] = c
                    if backtrack(eidx + 1):
                        return True
                    colours[eidx] = -1
            return False

        if backtrack(0):
            return colours
        return None

    # Try from delta upward (Vizing: at most delta + 1 for simple, Shannon bound for multi)
    for k in range(delta, delta + 4):
        result = try_colouring(k)
        if result is not None:
            return edges, result

    # Fallback
    return edges, try_colouring(delta + 5)


def draw_curved_edge(ax, p1, p2, colour, lw=2.2, curve=0.0):
    mid = ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    length = np.sqrt(dx**2 + dy**2)
    if length < 1e-8:
        return
    nx, ny = -dy / length, dx / length
    ctrl = (mid[0] + curve * nx, mid[1] + curve * ny)
    t = np.linspace(0, 1, 60)
    x = (1 - t) ** 2 * p1[0] + 2 * (1 - t) * t * ctrl[0] + t**2 * p2[0]
    y = (1 - t) ** 2 * p1[1] + 2 * (1 - t) * t * ctrl[1] + t**2 * p2[1]
    ax.plot(x, y, color=colour, linewidth=lw, solid_capstyle="round", zorder=1)


def draw_nodes(ax, positions):
    for i, (x, y) in enumerate(positions):
        circle = plt.Circle((x, y), 0.09, fc="white", ec=BLUE, lw=1.6, zorder=3)
        ax.add_patch(circle)
        ax.text(
            x,
            y,
            str(i),
            ha="center",
            va="center",
            fontsize=9,
            fontweight="bold",
            color=BLUE,
            zorder=4,
        )


def multiplicity_label(mult, pairs, n):
    """Short label for the graph."""
    is_simple = all(m <= 1 for m in mult)
    nonzero = [m for m in mult if m > 0]
    total_pairs = n * (n - 1) // 2

    if is_simple and len(nonzero) == total_pairs:
        return f"$K_{n}$  (4-simplex)" if n == 5 else f"$K_{n}$"

    # Show sorted edge multiplicities for non-zero edges
    nonzero.sort(reverse=True)
    return "(" + ",".join(str(m) for m in nonzero) + ")"


def draw_graph(ax, mult, pairs, n, title="", highlight=False):
    # 1. Optimise vertex layout to minimise crossings
    perm = optimize_layout(n, mult, pairs)
    circ_pos = circle_positions(n)
    vertex_pos = {}
    for pos_idx, orig_v in enumerate(perm):
        vertex_pos[orig_v] = circ_pos[pos_idx]

    ax.set_xlim(-1.15, 1.15)
    ax.set_ylim(-1.15, 1.15)
    ax.set_aspect("equal")
    ax.axis("off")

    if highlight:
        rect = FancyBboxPatch(
            (-1.12, -1.12),
            2.24,
            2.24,
            boxstyle="round,pad=0.05",
            fc="#eef7ee",
            ec=GREEN,
            lw=2.5,
            zorder=0,
        )
        ax.add_patch(rect)

    # 2. Proper edge colouring (minimum colours)
    edges, edge_colours = proper_edge_colouring(n, mult, pairs)
    num_colours_used = len(set(edge_colours))
    print(f"  {title}: {num_colours_used} colours for {len(edges)} edges")

    # 3. Group parallel edges by vertex pair for curve offsets
    from collections import defaultdict

    pair_edges = defaultdict(list)
    for eidx, (i, j) in enumerate(edges):
        key = (min(i, j), max(i, j))
        pair_edges[key].append(eidx)

    # 4. Draw edges
    for key, eidxs in pair_edges.items():
        m = len(eidxs)
        if m == 1:
            eidx = eidxs[0]
            i, j = edges[eidx]
            c = EDGE_COLOURS[edge_colours[eidx] % len(EDGE_COLOURS)]
            draw_curved_edge(ax, vertex_pos[i], vertex_pos[j], c, lw=2.2, curve=0.0)
        else:
            spread = 0.15 * (m - 1)
            offsets = np.linspace(-spread, spread, m)
            for k, eidx in enumerate(eidxs):
                i, j = edges[eidx]
                c = EDGE_COLOURS[edge_colours[eidx] % len(EDGE_COLOURS)]
                draw_curved_edge(
                    ax, vertex_pos[i], vertex_pos[j], c, lw=2.2, curve=offsets[k]
                )

    # 5. Draw nodes (labelled by position around circle)
    for pos_idx in range(n):
        x, y = circ_pos[pos_idx]
        circ = plt.Circle((x, y), 0.09, fc="white", ec=BLUE, lw=1.6, zorder=3)
        ax.add_patch(circ)
        ax.text(
            x,
            y,
            str(pos_idx),
            ha="center",
            va="center",
            fontsize=9,
            fontweight="bold",
            color=BLUE,
            zorder=4,
        )

    if title:
        ax.set_title(title, fontsize=11, pad=6, color=BLUE, fontweight="bold")


# ============================================================
# Main
# ============================================================

row_data = {}
for n in [2, 3, 4, 5]:
    graphs, pairs = enumerate_4regular(n)

    # Sort: non-simple first (by descending max mult), simple K_n last
    def sort_key(mult):
        is_simple = all(m <= 1 for m in mult)
        return (is_simple, -max(mult), mult)

    graphs.sort(key=sort_key)
    row_data[n] = (graphs, pairs)
    print(f"n={n}: {len(graphs)} graphs")

n_values = [2, 3, 4, 5]
row_counts = [len(row_data[n][0]) for n in n_values]
max_cols = max(row_counts)

fig_width = max(max_cols * 3.0, 12)
fig_height = len(n_values) * 3.3 + 1.0

fig = plt.figure(figsize=(fig_width, fig_height))

# Use GridSpec: one row per n value
outer = gridspec.GridSpec(
    len(n_values), 1, hspace=0.45, top=0.93, bottom=0.05, left=0.10, right=0.98
)

for row_idx, n in enumerate(n_values):
    graphs, pairs = row_data[n]
    ncols = len(graphs)

    inner = gridspec.GridSpecFromSubplotSpec(
        1, max_cols, subplot_spec=outer[row_idx], wspace=0.20
    )

    for col_idx in range(max_cols):
        ax = fig.add_subplot(inner[0, col_idx])
        if col_idx < ncols:
            mult = graphs[col_idx]
            is_simple = all(m <= 1 for m in mult)
            is_simplicial = (
                is_simple and sum(1 for m in mult if m > 0) == n * (n - 1) // 2
            )
            label = multiplicity_label(mult, pairs, n)
            draw_graph(ax, mult, pairs, n, title=label, highlight=is_simplicial)
        else:
            ax.axis("off")

    # Row label on the far left
    fig.text(
        0.07,
        outer[row_idx].get_position(fig).y0
        + (outer[row_idx].get_position(fig).y1 - outer[row_idx].get_position(fig).y0)
        / 2,
        f"$n = {n}$",
        fontsize=22,
        fontweight="bold",
        color=GREY,
        ha="center",
        va="center",
        rotation=90,
    )


plt.savefig("regular_graphs.png", dpi=300, bbox_inches="tight", facecolor="white")
plt.close()
print("Saved regular_graphs.png")
