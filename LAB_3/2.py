import random
import time

def simple_reflex_agent(percept):
    train_map = {0: "no_train", 1: "train"}
    obstacle_map = {0: "no_obstacle", 1: "obstacle"}
    emergency_map = {0: "neutral", 1: "emergency"}

    train_state = train_map[percept[0]]
    obstacle_state = obstacle_map[percept[1]]
    emergency_state = emergency_map[percept[2]]

    state = (train_state, obstacle_state, emergency_state)

    if state[2] == "emergency":
        return "Gate lower, siren on, signal red"

    if state[1] == "obstacle":
        return "Gate lower, siren on, signal red"

    rule_table = {
        ("train", "no_obstacle", "neutral"):
            "Gate lower, siren on, signal green",
        ("no_train", "no_obstacle", "neutral"):
            "Gate upper, siren off, signal red"
    }

    return rule_table[state]


environment = {
    "train": 0,
    "obstacle": 0,
    "emergency": 0
}

for step in range(15):
    percept = [
        environment["train"],
        environment["obstacle"],
        environment["emergency"]
    ]

    action = simple_reflex_agent(percept)

    print(f"Step {step+1}")
    print(f"Percept: {percept}")
    print(f"Action: {action}")

    environment["train"] = random.choice([0, 1])
    environment["obstacle"] = random.choice([0, 1])

    if random.random() < 0.1:
        environment["emergency"] = 1
    else:
        environment["emergency"] = 0

    print(f"Environment: {environment}")
    print("-" * 40)

    time.sleep(1)
