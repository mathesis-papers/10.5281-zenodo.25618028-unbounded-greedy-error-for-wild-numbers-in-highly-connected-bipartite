import argparse
from collections import Counter
import itertools
import json
from pathlib import Path


EDGES = (
    (0, 1, 0), (0, 3, 0), (0, 4, 0),
    (0, 2, 1), (0, 6, 1), (4, 5, 1), (6, 7, 1),
    (0, 5, 2), (0, 7, 2), (1, 2, 2), (1, 7, 2), (5, 6, 2),
    (2, 3, 3), (3, 4, 3),
)
OPTIMAL = (1, 5, 8, 9, 11)


def component_count(vertex_count, edges, wild, color):
    parents = list(range(vertex_count))

    def root(vertex):
        while parents[vertex] != vertex:
            parents[vertex] = parents[parents[vertex]]
            vertex = parents[vertex]
        return vertex

    for index, (left, right, edge_color) in enumerate(edges):
        if edge_color == color or wild & (1 << index):
            parents[root(left)] = root(right)
    return len({root(vertex) for vertex in range(vertex_count)})


def selected_indices(mask, edge_count):
    return [index for index in range(edge_count) if mask & (1 << index)]


def reachable_component_count(mask, color):
    neighbors = [0] * 8
    for index, (left, right, edge_color) in enumerate(EDGES):
        if edge_color == color or mask & (1 << index):
            neighbors[left] |= 1 << right
            neighbors[right] |= 1 << left
    remaining = (1 << 8) - 1
    components = 0
    while remaining:
        frontier = remaining & -remaining
        reached = 0
        while frontier:
            reached |= frontier
            next_frontier = 0
            for vertex in range(8):
                if frontier & (1 << vertex):
                    next_frontier |= neighbors[vertex]
            frontier = next_frontier & ~reached
        remaining &= ~reached
        components += 1
    return components


def solve():
    edge_count = len(EDGES)
    counts = [tuple(component_count(8, EDGES, mask, color) for color in range(4))
              for mask in range(1 << edge_count)]
    for mask, profile in enumerate(counts):
        assert profile == tuple(reachable_component_count(mask, color) for color in range(4))
    dips = [tuple(sum(before - after for before, after in zip(counts[mask], counts[mask | (1 << edge)]))
                  for edge in range(edge_count)) for mask in range(1 << edge_count)]
    feasible = [mask for mask, profile in enumerate(counts) if profile == (1, 1, 1, 1)]
    minimum = min(bin(mask).count('1') for mask in feasible)
    optimum = sum(1 << index for index in OPTIMAL)
    assert counts[optimum] == (1, 1, 1, 1)
    assert minimum == 5
    assert counts[0] == (5, 4, 3, 6)
    frontier = [0]
    visited = {0}
    rows = []
    terminal = []
    while frontier:
        mask = frontier.pop()
        if counts[mask] == (1, 1, 1, 1):
            terminal.append(mask)
            rows.append({'wild_edges': selected_indices(mask, edge_count), 'terminal': True})
            continue
        candidates = [edge for edge in range(edge_count) if not mask & (1 << edge)]
        keys = {edge: (dips[mask][edge], tuple(sorted(dips[mask | (1 << edge)], reverse=True)))
                for edge in candidates}
        maximum = max(keys.values())
        choices = [edge for edge in candidates if keys[edge] == maximum]
        assert maximum[0] > 0
        rows.append({'wild_edges': selected_indices(mask, edge_count), 'terminal': False,
                     'maximum_dip': maximum[0], 'potential': list(maximum[1]),
                     'choices': choices})
        for edge in choices:
            successor = mask | (1 << edge)
            if successor not in visited:
                visited.add(successor)
                frontier.append(successor)
    assert terminal and {bin(mask).count('1') for mask in terminal} == {6}
    rows.sort(key=lambda row: (len(row['wild_edges']), row['wild_edges']))
    transitions = sum(len(row.get('choices', [])) for row in rows)
    return {'schema_version': 1, 'graph': {'vertices': 8, 'edge_order': EDGES, 'colors': 4},
            'scope': 'All edge subsets for the optimum; all reachable greedy states and all tied choices for the wheel.',
            'edge_subsets': len(counts), 'color_connecting_subsets': len(feasible),
            'component_counts_crosschecked': 4 * len(counts),
            'minimum_wild_number': minimum, 'optimal_edges': list(OPTIMAL),
            'initial_components': counts[0], 'reachable_greedy_states': len(visited),
            'terminal_greedy_states': len(terminal), 'greedy_transitions': transitions,
            'greedy_output_sizes': sorted({bin(mask).count('1') for mask in terminal}),
            'states_by_size': dict(sorted(Counter(bin(mask).count('1') for mask in visited).items())),
            'states': rows}


def check_amalgam_components():
    for copies in (1, 2, 3):
        edges = tuple((0 if left == 0 else left + 7 * block,
                       0 if right == 0 else right + 7 * block, color)
                      for block in range(copies) for left, right, color in EDGES)
        masks = [0, sum(1 << index for index in OPTIMAL), (1 << len(EDGES)) - 1]
        for local in itertools.product(masks, repeat=copies):
            combined = sum(mask << (len(EDGES) * block) for block, mask in enumerate(local))
            for color in range(4):
                expected = 1 + sum(component_count(8, EDGES, mask, color) - 1 for mask in local)
                assert component_count(7 * copies + 1, edges, combined, color) == expected


def profile(n, edges, chosen):
    labels = []
    for color in range(4):
        group = list(range(n))
        for i, (x, y, c) in enumerate(edges):
            if (c == color or i in chosen) and group[x] != group[y]:
                group = [group[x] if a == group[y] else a for a in group]
        labels.append(group)
    return (tuple(len(set(g)) for g in labels),
            [sum(g[x] != g[y] for g in labels) for x, y, _ in edges])


def check_bipartite(rows, s):
    # Label left vertices 0,...,8s-1 and right vertices 8s,...,16s-1.
    bridges = [(s*x+i, s*(8+y)+i, c) for x, y, c in EDGES for i in range(s)]
    internal = [(s*x+i, s*(8+x)+(i+d) % s, d//2 if d < 8 else 0)
                for x in range(8) for i in range(s) for d in range(s)]
    edges = bridges + internal
    assert len({(x, y) for x, y, _ in edges if x < 8*s <= y}) == len(edges)
    trials = 0
    for row in rows:
        state = set(row['wild_edges'])
        chosen = {s*i + i % s for i in state}
        def compare(base, lifted):
            counts, dips = profile(8, EDGES, base)
            big_counts, big_dips = profile(16*s, edges, lifted)
            assert counts == big_counts
            assert big_dips == [d for d in dips for _ in range(s)] + [0]*len(internal)
            return big_dips
        before = compare(state, chosen)
        if row['terminal']:
            assert max(before) == 0
            continue
        keys = {}
        for j in range(len(bridges)):
            if j not in chosen:
                after = compare(state | {j//s}, chosen | {j})
                keys[j] = before[j], tuple(sorted(after, reverse=True))
                trials += 1
        best = max(keys.values())
        assert best[0] > 0
        assert [j for j in keys if keys[j] == best] == [
            i*s+t for i in row['choices'] for t in range(s)]
    return dict(s=s, vertices=16*s, edges=len(edges), states=len(rows),
                bridge_candidates=trials, representatives='one lift per reachable wheel state')


def main():
    if not __debug__:
        raise SystemExit("Run without optimization to enable assertions.")
    parser = argparse.ArgumentParser(description='Exact finite checks for the four-color wheel and component additivity.')
    parser.add_argument('--output', type=Path)
    arguments = parser.parse_args()
    result = solve()
    result['bipartite_checks'] = [check_bipartite(result['states'], s) for s in (8, 9)]
    check_amalgam_components()
    result['amalgam_component_checks'] = {'copies': [1, 2, 3], 'local_masks': ['empty', 'optimal', 'all'],
                                            'color_identities': 156}
    content = json.dumps(result, indent=2) + '\n'
    if arguments.output:
        arguments.output.write_text(content)
    else:
        print(content, end='')


if __name__ == '__main__':
    main()
