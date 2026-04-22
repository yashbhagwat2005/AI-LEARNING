cities = [
    "kachchh","banaskantha","patan","mehsana","sabarkantha",
    "gandhinagar","ahmedabad","surendranagar","rajkot",
    "jamnagar","porbandar","junagadh","amreli","bhavnagar",
    "anand","kheda","panchmahal","dahod","vadodara",
    "bharuch","narmada","surat","navsari","valsad","dang"
]

cities_index = {cities[i]: i for i in range(len(cities))}

map_matrix = [
[0,1,1,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[1,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[1,1,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[0,0,1,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[0,1,0,1,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0],
[0,0,0,1,1,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,1,0,1,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0,0],
[1,0,1,0,0,0,1,0,1,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0],
[1,0,0,0,0,0,0,1,0,1,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,0,0,1,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,0,0,1,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,1,1,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,1,0,0,0,0,0,0,1,0,1,0,0,1,0,0,0,0,0,0],
[0,0,0,0,0,1,1,0,0,0,0,0,0,0,1,0,1,0,1,0,0,0,0,0,0],
[0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,1,1,0,0,0,0,0,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,0,0,0,0,0,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,0,1,1,0,0,0,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,1,0,0,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,1,0,0,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,1,0,1],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,0]
]

colors = ["red","green","blue","yellow"]

domains = {c: set(colors) for c in cities}


def is_safe(var, val, assignment):
    i = cities_index[var]
    for j in range(len(cities)):
        if map_matrix[i][j] == 1:
            neighbor = cities[j]
            if neighbor in assignment and assignment[neighbor] == val:
                return False
    return True


def select_var(assignment):
    unassigned = [c for c in cities if c not in assignment]
    return max(unassigned, key=lambda x: sum(map_matrix[cities_index[x]]))


def ac3(queue):
    removed = []
    while queue:
        xi, xj = queue.pop(0)
        if revise(xi, xj, removed):
            if len(domains[xi]) == 0:
                return False, removed
            for k in range(len(cities)):
                if map_matrix[cities_index[xi]][k] == 1:
                    xk = cities[k]
                    if xk != xj:
                        queue.append((xk, xi))
    return True, removed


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



def backtrack(assignment):
    if len(assignment) == len(cities):
        return assignment

    var = select_var(assignment)

    for val in domains[var]:
        if is_safe(var, val, assignment):
            assignment[var] = val

            queue = []
            for j in range(len(cities)):
                if map_matrix[cities_index[var]][j] == 1:
                    queue.append((cities[j], var))

            ok, removed = ac3(queue)

            if ok:
                result = backtrack(assignment)
                if result:
                    return result

            del assignment[var]
            for v, value in removed:
                domains[v].add(value)

    return None


for k in range(1,5):
    colors = ["red","green","blue","yellow"][:k]
    domains = {c: set(colors) for c in cities}
    result = backtrack({})
    if result:
        print("minimum colors =", k)
        break
print (result)