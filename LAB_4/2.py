
def heuristic_cost(current_location,goal):
    return abs(current_location[0]-goal[0])+abs(current_location[1]-goal[1])
def priority_queue(frontier):
    min_index = 0
    for i in range (len(frontier)):
       if frontier[i]["Path_cost"] < frontier[min_index]["Path_cost"]:
           min_index = i
    return frontier.pop(min_index)
def legal_moves(current,frontier):
    for move in moves:
        try:
            if(grid[current["Current"][0]+move[0]][current["Current"][1]+move[1]]==0):
                node = {
                    "Current" : (current["Current"][0]+move[0],current["Current"][1]+move[1]),
                    "Parent" : current,
                    "Path_cost" : heuristic_cost((current["Current"][0]+move[0],current["Current"][1]+move[1]),goal)
                }
                frontier.append(node)
        except IndexError:
            continue
    return frontier
grid = [
[1,1,0,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
[1,1,0,1,1,0,1,1,0,1,1,1,1,0,1,1,1,0,1,1,1,0],
[0,0,0,0,0,0,1,1,0,1,1,1,1,0,1,1,1,0,1,1,1,0],
[1,1,0,1,1,0,1,1,0,1,1,1,1,0,1,1,1,0,1,1,1,0],
[1,1,0,1,1,0,1,1,0,1,1,1,1,0,1,1,1,0,1,1,1,0],
[1,0,1,1,1,0,1,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0],
[1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1],
[1,0,1,1,1,1,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0],
[1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[1,1,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,0,1,1,1,0],
[1,1,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,0,1,1,1,0],
[1,1,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,0,1,1,1,0],
[1,1,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,0,1,1,1,0],
[1,1,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,0,1,1,1,0],
[1,1,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,0,1,1,1,0],
[1,1,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,0,1,1,1,0],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]

start = (7,6)
goal = (6,14)
moves = [(-1,0),(1,0),(0,-1),(0,1)]
node = {
    "Current" : (start[0],start[1]),
    "Parent" : None,
    "Path_cost" : 0
}
frontier = [node]
explored = []
path = []
while frontier:
    current_node = priority_queue(frontier)
    if (current_node["Current"]==goal):
        path.append(current_node)
        break
    if current_node["Current"] not in explored:
            explored.append(current_node["Current"])
            frontier = legal_moves(current_node,frontier)
for path_node in path:

    goal_list = []
    temp = path_node

    while temp is not None:
        goal_list.append(temp["Current"])
        temp = temp["Parent"]

    goal_list.reverse()

    print("Route:")
    for index in range(len(goal_list)):
        if index == len(goal_list) - 1:
            print(f"{goal_list[index]}")
        else:
            print(f"{goal_list[index]} -> ", end="")



