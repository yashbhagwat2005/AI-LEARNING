cities = [
    "Chicago","Detroit","Cleveland","Indianapolis","Columbus",
    "Buffalo","Pittsburgh","Syracuse","Philadelphia","Baltimore",
    "New York","Providence","Boston","Portland"
]

cities_index = {
    "Chicago":0,
    "Detroit":1,
    "Cleveland":2,
    "Indianapolis":3,
    "Columbus":4,
    "Buffalo":5,
    "Pittsburgh":6,
    "Syracuse":7,
    "Philadelphia":8,
    "Baltimore":9,
    "New York":10,
    "Providence":11,
    "Boston":12,
    "Portland":13
}

city_map = [
#  Ch  De  Cl  In  Co  Bu  Pi  Sy  Ph  Ba  NY  Pr  Bo  Po
[  0,283,345,182,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Chicago
[283,  0,169,  0,  0,256,  0,  0,  0,  0,  0,  0,  0,  0],  # Detroit
[345,169,  0,  0,144,189,134,  0,  0,  0,  0,  0,  0,  0],  # Cleveland
[182,  0,  0,  0,176,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Indianapolis
[  0,  0,144,176,  0,  0,185,  0,  0,  0,  0,  0,  0,  0],  # Columbus
[  0,256,189,  0,  0,  0,215,150,  0,  0,  0,  0,  0,  0],  # Buffalo
[  0,  0,134,  0,185,215,  0,  0,305,247,  0,  0,  0,  0],  # Pittsburgh
[  0,  0,  0,  0,  0,150,  0,  0,253,  0,254,  0,312,  0],  # Syracuse
[  0,  0,  0,  0,  0,  0,305,253,  0,101, 97,  0,  0,  0],  # Philadelphia
[  0,  0,  0,  0,  0,  0,247,  0,101,  0,  0,  0,  0,  0],  # Baltimore
[  0,  0,  0,  0,  0,  0,  0,254, 97,  0,  0,181,215,  0],  # New York
[  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,181,  0, 50,  0],  # Providence
[  0,  0,  0,  0,  0,  0,  0,  0,312,  0,215, 50,  0,107],  # Boston
[  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,107,  0]   # Portland
]


start_node = {
    "City": "Syracuse",
    "parent": None,
    "path": 0
}

frontier = [start_node]
paths = []

def in_parent_chain(node, city):
    while node is not None:
        if node["City"] == city:
            return True
        node = node["parent"]
    return False

while frontier:
    current_node = frontier.pop() 

    if current_node["City"] == "Chicago":
        paths.append(current_node)
        continue

    for i in range(len(cities)):
        if city_map[cities_index[current_node["City"]]][i] != 0:

            next_city = cities[i]

            if not in_parent_chain(current_node, next_city):

                new_node = {
                    "City": next_city,
                    "parent": current_node,
                    "path": current_node["path"] +
                            city_map[cities_index[current_node["City"]]][i]
                }

                frontier.append(new_node)

for path_node in paths:

    goal = []
    temp = path_node

    while temp is not None:
        goal.append(temp["City"])
        temp = temp["parent"]

    goal.reverse()

    print("Route:")
    for index in range(len(goal)):
        if index == len(goal) - 1:
            print(f"{goal[index]}   Total cost: {path_node['path']}")
        else:
            print(f"{goal[index]} -> ", end="")
