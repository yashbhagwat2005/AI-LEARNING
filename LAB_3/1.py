import random
import time

def simple_reflex_agent(percept):
    rule_table = {
        ("A", "clean"): "Move to room " + random.choice(["B", "C"]),
        ("A", "dirt"): "suck",
        ("B", "clean"): "Move to room " + random.choice(["A", "C"]),
        ("B", "dirt"): "suck",
        ("C", "clean"): "Move to room " + random.choice(["A", "B"]),
        ("C", "dirt"): "suck",
    }

    rooms = {1: "A", 2: "B", 3: "C"}
    status = {0: "dirt", 1: "clean"}

    current_room = rooms[percept[0]]
    current_status = status[percept[1]]
    return rule_table[(current_room, current_status)]


environment = {
    "A": "clean",
    "B": "clean",
    "C": "clean"
}

agent_room = "A"
room_to_num = {"A": 1, "B": 2, "C": 3}

for step in range(20):
    percept = [
        room_to_num[agent_room],
        0 if environment[agent_room] == "dirt" else 1
    ]

    action = simple_reflex_agent(percept)

    print(f"Step {step+1}")
    print(f"Agent in room: {agent_room}")
    print(f"Room status: {environment[agent_room]}")
    print(f"Action: {action}")

    if action == "suck":
        environment[agent_room] = "clean"
    elif "Move to room" in action:
        agent_room = action[-1]
    
    list = ["A","B","C"]
    list.remove (agent_room)    
    environment[random.choice(list)] = "dirt"
    
    print(f"Environment: {environment}")
    print("-" * 40)

    time.sleep(1)
