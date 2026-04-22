root = (
    (7,2,4),
    (5,0,6),
    (8,3,1)
)

goal = (
    (0,1,2),
    (3,4,5),
    (6,7,8)
)

start_state = {
    "State": root,
    "Parent": None,
    "Last_move": None,
    "Empty": (1,1)
}

def legal_move(current_node, move):
    try:
        x = current_node["Empty"][0]
        y = current_node["Empty"][1]
        new_x = x + move[0]
        new_y = y + move[1]

        if not (0 <= new_x < 3 and 0 <= new_y < 3):
            return None

        temp_state = [list(row) for row in current_node["State"]]

        temp_state[x][y], temp_state[new_x][new_y] = temp_state[new_x][new_y], temp_state[x][y]

        new_state = tuple(tuple(row) for row in temp_state)

        return {
            "State": new_state,
            "Parent": current_node,
            "Last_move": move,
            "Empty": (new_x, new_y)
        }

    except:
        return None

def in_frontier(node, frontier):
    for f in frontier:
        if node["State"] == f["State"]:
            return True
    return False

moves = [(-1,0),(1,0),(0,-1),(0,1)]

frontier = [start_state]
explored = set()
success_node = None
count = 0
while frontier:
    current_node = frontier.pop()
    count+=1
    if (count%10==0):
        print(f"Iterations: {count} | States explored: {len(explored)} | Queue size: {len(frontier)}")

    if current_node["State"] == goal:
        success_node = current_node
        break

    explored.add(current_node["State"])

    for move in moves:
        child = legal_move(current_node, move)

        if child is None:
            continue

        if child["State"] not in explored and not in_frontier(child, frontier):
            frontier.append(child)

if success_node:
    path = []
    node = success_node

    while node:
        path.append(node["State"])
        node = node["Parent"]

    for state in reversed(path):
        for row in state:
            print(row)
        print()
else:
    print("No solution found")