cities = [
    "Chicago","Detroit","Cleveland","Indianapolis","Columbus",
    "Buffalo","Pittsburgh","Syracuse","Philadelphia","Baltimore",
    "New York","Providence","Boston","Portland"
]

cities_index = {
    "Chicago":0,"Detroit":1,"Cleveland":2,"Indianapolis":3,"Columbus":4,
    "Buffalo":5,"Pittsburgh":6,"Syracuse":7,"Philadelphia":8,"Baltimore":9,
    "New York":10,"Providence":11,"Boston":12,"Portland":13
}

city_map = [
[0,283,345,182,0,0,0,0,0,0,0,0,0,0],
[283,0,169,0,0,256,0,0,0,0,0,0,0,0],
[345,169,0,0,144,189,134,0,0,0,0,0,0,0],
[182,0,0,0,176,0,0,0,0,0,0,0,0,0],
[0,0,144,176,0,0,185,0,0,0,0,0,0,0],
[0,256,189,0,0,0,215,150,0,0,0,0,0,0],
[0,0,134,0,185,215,0,0,305,247,0,0,0,0],
[0,0,0,0,0,150,0,0,253,0,254,0,312,0],
[0,0,0,0,0,0,305,253,0,101,97,0,0,0],
[0,0,0,0,0,0,247,0,101,0,0,0,0,0],
[0,0,0,0,0,0,0,254,97,0,0,181,215,0],
[0,0,0,0,0,0,0,0,0,0,181,0,50,0],
[0,0,0,0,0,0,0,0,312,0,215,50,0,107],
[0,0,0,0,0,0,0,0,0,0,0,0,107,0]
]

heuristic = {
    "Boston":0,"Providence":50,"Portland":107,"New York":215,
    "Philadelphia":270,"Baltimore":360,"Syracuse":260,"Buffalo":400,
    "Pittsburgh":470,"Cleveland":550,"Columbus":640,"Detroit":610,
    "Indianapolis":780,"Chicago":860
}

def priority_queue(frontier):
    min_index = 0
    for i in range(len(frontier)):
        if frontier[i]["Path_cost"] < frontier[min_index]["Path_cost"]:
            min_index = i
    return frontier.pop(min_index)

def greedy_best_first_search(start, goal):
    node = {
        "Current": start,
        "Parent": None,
        "Path_cost": heuristic[start],
        "Actual_cost": 0
    }

    frontier = [node]
    explored = []

    while frontier:
        current_node = priority_queue(frontier)

        if current_node["Current"] == goal:
            break

        if current_node["Current"] not in explored:
            explored.append(current_node["Current"])
            index = cities_index[current_node["Current"]]

            for i in range(len(city_map[index])):
                if city_map[index][i] != 0:
                    neighbor = cities[i]
                    if neighbor not in explored:
                        new_node = {
                            "Current": neighbor,
                            "Parent": current_node,
                            "Path_cost": heuristic[neighbor],
                            "Actual_cost": current_node["Actual_cost"] + city_map[index][i]
                        }
                        frontier.append(new_node)

    path = []
    temp = current_node
    while temp is not None:
        path.append(temp["Current"])
        temp = temp["Parent"]
    path.reverse()

    return path, current_node["Actual_cost"], len(explored)

path, cost, explored_count = greedy_best_first_search("Chicago", "Boston")

print("Greedy Route:")
for i in range(len(path)):
    if i == len(path) - 1:
        print(path[i])
    else:
        print(path[i], "->", end=" ")

print("Total Cost:", cost)
print("Cities Explored:", explored_count)
