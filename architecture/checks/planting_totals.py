"""Simulate rules for hiding small groups in planting totals and count the leaks.

Run: python3 planting_totals.py (under a minute). See ../slice-1-design.md.

Land is split into cells: one agrarian area and one water area, or none. Every total is a sum of cells.
Farmers can have fields in several cells. The attacker can add and subtract any number of visible totals.
"""
import random
from itertools import combinations

LIMIT = 5
PRIME = 2_147_483_647


def rank(rows, without=frozenset()):
    """Number of independent rows, leaving out some columns. Gaussian elimination modulo a large prime."""
    rows = [[x for i, x in enumerate(row) if i not in without] for row in rows]
    done = 0
    for column in range(len(rows[0]) if rows else 0):
        pivot = next((i for i in range(done, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[done], rows[pivot] = rows[pivot], rows[done]
        top = rows[done]
        for i in range(done + 1, len(rows)):
            factor = rows[i][column]
            if factor:
                rows[i] = [(a * top[column] - b * factor) % PRIME for a, b in zip(rows[i], top)]
        done += 1
    return done


def random_world(r):
    """Returns the farmers in each cell and the cells in each area."""
    cells = []
    waters = r.randint(0, 3)
    for d in range(r.randint(2, 4)):
        for a in range(r.randint(1, 3)):
            cells.append((d, a, None))
            cells += [(d, a, w) for w in range(waters) if r.random() < 1 / 3]
    farmers = {}
    crowded = r.choice(cells)
    for farmer in range(r.randint(8, 22)):
        for _ in range(r.randint(2, 4) if r.random() < 0.25 else 1):
            farmers.setdefault(crowded if r.random() < 1 / 3 else r.choice(cells), set()).add(farmer)
    areas = {}
    for cell in farmers:
        d, a, w = cell
        for area in [('country',), ('district', d), ('agrarian', d, a)] + ([('water', w)] if w is not None else []):
            areas.setdefault(area, set()).add(cell)
    return farmers, areas


def count(farmers, cells):
    return len(set().union(*(farmers[c] for c in cells))) if cells else 0


def rows_of(farmers, areas, visible):
    return [[int(c in areas[area]) for c in farmers] for area in visible]


def leaks_one_step(farmers, areas, visible):
    """The first rule: a small area, or what remains when ONE area is taken out of another."""
    rows = rows_of(farmers, areas, visible)
    known = rank(rows)
    groups = list(areas.values()) + [p - k for p in areas.values() for k in areas.values()]
    return any(0 < count(farmers, g) < LIMIT and rank(rows + [[int(c in g) for c in farmers]]) == known
               for g in groups)


def leaks(farmers, areas, visible):
    """Whether ANY combination of visible totals depends only on the land of one to four farmers.

    Without the cells of such a group, fewer independent totals are left."""
    rows = rows_of(farmers, areas, visible)
    known = rank(rows)
    people = sorted(set().union(*farmers.values()))
    tried = set()
    for group in combinations(people, min(LIMIT - 1, len(people))):
        cells = frozenset(i for i, c in enumerate(farmers) if farmers[c] <= set(group))
        if cells and cells not in tried:
            tried.add(cells)
            if rank(rows, cells) < known:
                return True
    return False


def choose(farmers, areas, check):
    """Country, districts, agrarian areas, then water areas, largest first. Show an area only if it is safe."""
    order = ['country', 'district', 'agrarian', 'water']
    visible = []
    for area in sorted(areas, key=lambda a: (order.index(a[0]), -count(farmers, areas[a]), a)):
        if count(farmers, areas[area]) >= LIMIT and not check(farmers, areas, visible + [area]):
            visible.append(area)
    return visible


if __name__ == '__main__':
    for name, check in (('one area taken out of another', leaks_one_step), ('any combination', leaks)):
        r = random.Random(7)
        cases, bad, shown, large = 200, 0, 0, 0
        for _ in range(cases):
            farmers, areas = random_world(r)
            visible = choose(farmers, areas, check)
            bad += leaks(farmers, areas, visible)
            shown += len(visible)
            large += sum(count(farmers, cells) >= LIMIT for cells in areas.values())
        print(f'{name}: {cases} cases, {bad} leaks, {100 * shown // large}% of areas with five farmers shown')
