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

def fitness(path):
    total_map_cost = 0
    for i in range (0,len(path)-1):
        total_map_cost += map[cities_index[path[i]]][cities_index[path[i+1]]]
    total_map_cost += map[cities_index[path[-1]]][cities_index[path[0]]]
    return total_map_cost

def genrate_random_node():
    random_path_list = cities.copy()
    random.shuffle(random_path_list)
    random_path_string = ""
    for i in random_path_list:
        random_path_string+=i
    node = {
        "Path" : random_path_string,
        "Fitness" : fitness(random_path_string)
    }
    return node

def selection(population,k):
    k_states = []
    for i in range (0,k):
        k_states.append(random.choice(population))
    parent = min(k_states, key=lambda x: x["Fitness"])
    return parent

def reproduce(x,y):
    random_number = random.randint(0,len(x["Path"])-1)
    child_path = ""
    used = set()
    random_initial = random.randint(0,1)
    if(random_initial==0):
        for i in range (0,random_number+1):
            child_path+=x["Path"][i]
            used.add(x["Path"][i])

        for i in range (0,len(y["Path"])):
            if y["Path"][i] not in used:
                child_path+=y["Path"][i]
    else:
        for i in range (0,random_number+1):
            child_path+=y["Path"][i]
            used.add(y["Path"][i])

        for i in range (0,len(x["Path"])):
            if x["Path"][i] not in used:
                child_path+=x["Path"][i]


    return {
        "Path" : child_path,
        "Fitness" : fitness(child_path)
    }

def mutate(child):
    path = list(child["Path"])
    n = len(path)
    i = random.randint(0, n-1)
    if i == n-1:
        path[i], path[0] = path[0], path[i]
    else:
        path[i], path[i+1] = path[i+1], path[i]

    child["Path"] = "".join(path)
    child["Fitness"] = fitness(child["Path"])
    return child



        
def genetic_algorithm(k,genrations):
    genration = 0
    population = []
    population_values = []
    while (len(population)!=k):
        flag = 0
        node = genrate_random_node()
        if len(population)!=0:
            for i in population:
                if i["Path"]==node["Path"]:
                    flag = 1
                    break
        if(flag==1):
            continue
        population.append(node)
        population_values.append(node["Path"])
    best = min(population, key=lambda x: x["Fitness"])

    initial_best = best["Fitness"]
    initial_avg = sum(x["Fitness"] for x in population) / len(population)
    fitness_history = [best["Fitness"]]

    while (True and genration!=genrations):
        new_population = []
        for i in population:
            x = selection(population,3)
            y = selection(population,3)
            child = reproduce(x,y)
            mutation_probabilty = random.random()
            if (mutation_probabilty<0.3):
                child = mutate(child)
            new_population.append(child)
        population = new_population
        min_node = min(population, key=lambda x: x["Fitness"])
        if min_node["Fitness"] < best["Fitness"]:
            best = min_node
        fitness_history.append(best["Fitness"])
        genration+=1
    

    final_avg = sum(x["Fitness"] for x in population) / len(population)
    print(f"Population size      : {k}")
    print(f"Generations run      : {genrations}")
    print(f"Initial best cost    : {initial_best}")
    print(f"Final best cost      : {best['Fitness']}")
    print(f"Avg cost gen 0       : {initial_avg }")
    print(f"Avg cost last gen    : {final_avg}")
    print(f"Best path            : {best['Path']}")

    return best

print(genetic_algorithm(20,100))