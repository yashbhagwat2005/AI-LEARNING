grid = [
[0,0,0,0,0,6,0,0,0],
[0,5,9,0,0,0,0,0,8],
[2,0,0,0,8,0,0,0,0],
[0,4,5,0,0,0,0,0,0],
[0,0,3,0,0,0,0,0,0],
[0,0,6,0,3,0,5,0,0],
[0,0,0,0,7,0,0,0,0],
[0,0,0,0,0,0,0,0,0],
[0,0,0,5,0,0,0,0,2]
]

cells = [(r,c) for r in range(9) for c in range(9)]

domains = {}
for r,c in cells:
    if grid[r][c] == 0:
        domains[(r,c)] = set(range(1,10))
    else:
        domains[(r,c)] = {grid[r][c]}

# neighbors
neighbors = {}
for r,c in cells:
    n = set()

    # row + col
    for i in range(9):
        if i != c:
            n.add((r,i))
        if i != r:
            n.add((i,c))

    # box
    br, bc = (r//3)*3, (c//3)*3
    for i in range(br, br+3):
        for j in range(bc, bc+3):
            if (i,j) != (r,c):
                n.add((i,j))

    neighbors[(r,c)] = list(n)


def revise(xi, xj, removed):
    revised = False
    to_remove = set()

    for x in domains[xi]:
        if all(x == y for y in domains[xj]):
            to_remove.add(x)

    for val in to_remove:
        domains[xi].remove(val)
        removed.append((xi, val))
        revised = True

    return revised

def ac3():
    queue = [(xi, xj) for xi in cells for xj in neighbors[xi]]
    removed_count = 0

    while queue:
        xi, xj = queue.pop(0)

        removed = []
        if revise(xi, xj, removed):
            removed_count += len(removed)

            if len(domains[xi]) == 0:
                return False, removed_count

            for xk in neighbors[xi]:
                if xk != xj:
                    queue.append((xk, xi))

    return True, removed_count


ok, removed_count = ac3()

print("values removed:", removed_count)

print("\ndomain sizes grid:")
for r in range(9):
    row = []
    for c in range(9):
        row.append(str(len(domains[(r,c)])))
    print(" ".join(row))

if not ok:
    print("\nresult: some domain became 0 (unsolvable)")
else:
    all_one = all(len(domains[cell]) == 1 for cell in cells)
    if all_one:
        print("\nresult: solved completely by ac3")
    else:
        print("\nresult: partially reduced, needs backtracking")