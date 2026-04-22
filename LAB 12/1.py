teams = ["p1","p2","p3","p4","p5","p6"]

domains = {t: {"r1","r2","r3"} for t in teams}

neighbors = {
    "p1": ["p2","p3","p6"],
    "p2": ["p1","p3","p4"],
    "p3": ["p1","p2","p5"],
    "p4": ["p2","p6"],
    "p5": ["p3","p6"],
    "p6": ["p1","p4","p5"]
}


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


def ac3(queue):
    removed = []

    while queue:
        xi, xj = queue.pop(0)

        if revise(xi, xj, removed):
            if len(domains[xi]) == 0:
                return False

            for xk in neighbors[xi]:
                if xk != xj:
                    queue.append((xk, xi))

    return True


queue = []
for xi in teams:
    for xj in neighbors[xi]:
        queue.append((xi, xj))


print("before ac3:", domains)
ac3(queue)
print("after ac3:", domains)


domains["p1"] = {"r1"}

queue = [(n, "p1") for n in neighbors["p1"]]

ac3(queue)

print("\nafter assigning p1 = r1:")
for t in teams:
    print(t, domains[t])