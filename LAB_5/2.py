goal = (0,0,1,3,3)
moves = ((0,1),(0,2),(1,1),(2,0))
def no_cycle(node,new_state):
    temp = node
    while temp is not None:
        if temp["State"] == new_state:
            return False
        temp = temp["Parent"]
    return True

def child_node(node,move):
    x = move[0]
    y = move[1]
    if (node["State"][2]==0):
        new_state = (node["State"][0]-x,node["State"][1]-y,1,node["State"][3]+x,node["State"][4]+y)
        for i in new_state:
            if i<0:
                return None
        if(new_state[0]>0 and new_state[1]>new_state[0]):
            return None
        if (new_state[3]>0 and new_state[3]<new_state[4]):
            return None
    elif (node["State"][2]==1):
        new_state = (node["State"][0]+x,node["State"][1]+y,0,node["State"][3]-x,node["State"][4]-y)
        for i in new_state:
            if i<0:
                return None
        if(new_state[0]>0 and new_state[1]>new_state[0]):
            return None
        if (new_state[3]>0 and new_state[3]<new_state[4]):
            return None
    if (no_cycle(node,new_state)):
            return {
                "State" : new_state,
                "Parent" : node,
                "Move" : move
            }
    return None



def recursive_dls(node, limit):

    if node["State"] == goal:
        return node
    elif limit == 0:
        return "Cutoff"
    else:
        cutoff_occurence = False
        for move in moves:
            child = child_node(node, move)
            if child is not None:
                result = recursive_dls(child, limit-1)
                if result != "Cutoff" and result != "Failure":
                    return result
                if result == "Cutoff":
                    cutoff_occurence = True
        if cutoff_occurence:
            return "Cutoff"
        else:
            return "Failure"

def dls(node, start_limit):
    current_limit = start_limit
    
    while True:
        result = recursive_dls(node, current_limit)
        
        if result != "Cutoff":
            print("------------------------------------------")
            print(current_limit)
            print("------------------------------------------")
            return result
        
        current_limit += 1

start = {
    "State": (3,3,0,0,0),
    "Parent" : None,
    "Move" : None
}

result = dls(start,3)
print(result)
