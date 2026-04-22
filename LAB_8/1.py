import random
map = [
    [0, 10, 15, 20, 25, 30, 35, 40],
    [12, 0, 35, 15, 20, 25, 30, 45],
    [25, 30, 0, 10, 40, 20, 15, 35],
    [18, 25, 12, 0, 15, 30, 20, 10],
    [22, 18, 28, 20, 0, 15, 25, 30],
    [35, 22, 18, 28, 12, 0, 40, 20],
    [30, 35, 22, 18, 28, 32, 0, 15],
    [40, 28, 35, 22, 18, 25, 12, 0 ]
]
cities = ["A","B","C","D","E","F","G","H"]
cities_index = {
    "A" : 0,
    "B" : 1,
    "C" : 2,
    "D" : 3,
    "E" : 4,
    "F" : 5,
    "G" : 6,
    "H" : 7
}

def neighbours(Node):
    new_neighbours = []
    for i in range (0,len(cities)):
        for j in range (i+1,len(cities)):
            new_path = Node["path"].copy()
            temp = new_path[i]
            new_path[i] = new_path[j]
            new_path[j] = temp
            new_node = {
                "path" : new_path,
                "cost" : objective_function(new_path)
            }
            new_neighbours.append(new_node)
    return new_neighbours

def objective_function(path):
    total_cost = 0
    for i in range (0,len(path)-1):
        total_cost+=map[cities_index[path[i]]][cities_index[path[i+1]]]
    total_cost += map[cities_index[path[-1]]][cities_index[path[0]]]
    return total_cost

def random_genrate_node():
    random_path = cities.copy()
    random.shuffle(random_path)
    random_node = {
        "path" : random_path,
        "cost" : objective_function(random_path)
    }
    return random_node

def local_beam(k):
    k_states = []
    while(len(k_states)!=k):
        random_node = random_genrate_node()
        flag = False
        if (len(k_states)!=0):
            for i in k_states:
                if i["path"]==random_node["path"]:
                    flag = True
        if(flag!=True):
            k_states.append(random_node)
    k_states.sort(key=lambda x: x["cost"])
    best_path = k_states[0]
    iterations = 0
    while(True):
        iterations+=1
        all_neighbours = []
        for i in k_states:
            i_neighbours=neighbours(i)
            for j in i_neighbours:
                all_neighbours.append(j)
        all_neighbours.sort(key=lambda x: x["cost"])
        k_states = []
        for i in range (0,k):
            k_states.append(all_neighbours[i])
        if k_states[0]["cost"]>=best_path["cost"]:
            break
        best_path = k_states[0]
    return best_path,iterations
print("-------------------------------------------------------------------")
print("for k = 3")
path_cost,iterations = local_beam(3)
print(path_cost)
print("Number of iterations: ",iterations)
print("-------------------------------------------------------------------")
print("for k = 5")
path_cost,iterations = local_beam(5)
print(path_cost)
print("Number of iterations: ",iterations)
print("-------------------------------------------------------------------")
print("for k = 10")
path_cost,iterations = local_beam(10)
print(path_cost)
print("Number of iterations: ",iterations)
print("-------------------------------------------------------------------")


