people = [
    "Raj","Priya","Aarav","Sunil","Akash",
    "Neha1","Sneha","Rahul","Arjun1","Arjun2",
    "Pooja1","Pooja2","Maya"
]

people_index = {
    "Raj":0,
    "Priya":1,
    "Aarav":2,
    "Sunil":3,
    "Akash":4,
    "Neha1":5,
    "Sneha":6,
    "Rahul":7,
    "Arjun1":8,
    "Arjun2":9,
    "Pooja1":10,
    "Pooja2":11,
    "Maya":12
}

network = [
#R  P  A  S  Ak N1 Sn Rl Ar1 Ar2 P1 P2 My
[0,1,0,1,0,1,0,0,0,0,0,0,0],  # Raj
[1,0,1,0,1,0,0,0,0,0,0,0,0],  # Priya
[0,1,0,0,0,1,0,0,1,0,0,0,0],  # Aarav
[1,0,0,0,1,0,1,0,0,0,0,0,0],  # Sunil
[0,1,0,1,0,1,0,0,0,0,0,0,0],  # Akash
[1,0,1,0,1,0,0,1,0,0,0,0,0],  # Neha1
[0,0,0,1,0,0,0,1,0,0,0,0,0],  # Sneha
[0,0,0,0,0,1,1,0,0,1,1,0,0],  # Rahul
[0,0,1,0,0,0,0,0,0,0,0,0,0],  # Arjun1
[0,0,0,0,0,0,0,1,0,0,0,0,1],  # Arjun2
[0,0,0,0,0,0,0,1,0,0,0,1,0],  # Pooja1
[0,0,0,0,0,0,0,0,0,0,1,0,0],  # Pooja2
[0,0,0,0,0,0,0,0,0,1,0,0,0]   # Maya
]




start_node = {
    "City": "Raj",
    "parent": None,
    "depth": 0
}

frontier = [start_node]
tree = []

while frontier:
    current_node = frontier.pop()

    tree.append(current_node)

    current_index = people_index[current_node["City"]]

    for i in range(len(people)):
        if network[current_index][i] == 1:

            next_person = people[i]

            already_in_tree = False
            for node in tree:
                if node["City"] == next_person:
                    already_in_tree = True
                    break

            if not already_in_tree:
                new_node = {
                    "City": next_person,
                    "parent": current_node,
                    "depth": current_node["depth"] + 1
                }

                frontier.append(new_node)

print("DFS Tree:")
for node in tree:
    if node["parent"] is not None:
        print(node["parent"]["City"], "->", node["City"])
