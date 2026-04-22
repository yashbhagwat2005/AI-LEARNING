import random

def is_goal(state):
    return state[0] == 'C' and state[1] == 'C'


def actions(state):
    return ['CLEAN', 'MOVE']


def results(state, action):
    A, B, pos = state
    outcomes = []

    if action == 'CLEAN':
        if pos == 'A':
            # Clean A
            if A == 'D':
                outcomes.append(('C', B, pos))  
                outcomes.append(('C', 'C', pos))  
            else:
                outcomes.append(('D', B, pos))
        else:
            if B == 'D':
                outcomes.append((A, 'C', pos))
                outcomes.append(('C', 'C', pos))
            else:
                outcomes.append((A, 'D', pos))

    elif action == 'MOVE':
        if pos == 'A':
            outcomes.append((A, B, 'B'))
        else:
            outcomes.append((A, B, 'A'))

    return outcomes


def and_or_search(state, path=[]):
    if is_goal(state):
        return []

    if state in path:
        return None

    for action in actions(state):
        plan = and_search(results(state, action), path + [state])

        if plan is not None:
            return [action, plan]

    return None


def and_search(states, path):
    plans = []

    for s in states:
        plan = and_or_search(s, path)
        if plan is None:
            return None
        plans.append(plan)

    return plans



initial_state = ('D', 'D', 'A')

plan = and_or_search(initial_state)

print("Plan:")
print(plan)