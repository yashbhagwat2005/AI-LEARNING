import statistics
import random
def get_neighbours(board):
    neighbours = []
    for i in range (len(board)):
        for j in range (len(board)):
            if (board[i]!=j):
                new_board = board.copy()
                new_board[i] = j
                neighbours.append(new_board)
    return neighbours


def objective_function(board):
    points = 0
    for i in range(len(board)):
        for j in range(i+1,len(board)):
            if (board[i]==board[j]):
                points+=1
            elif(abs(i-j)==abs(board[i] - board[j])):
                points+=1
    return points
    

def steepest_fucntion(board):
    step = 0
    
    while True:
        current_value = objective_function(board)
        neighbours = get_neighbours(board)
        
        best_board = board
        best_value = current_value
        
        for neighbour in neighbours:
            value = objective_function(neighbour)
            if value < best_value:
                best_value = value
                best_board = neighbour
        
        if best_value < current_value:
            board = best_board
            step += 1
        else:
            break
    
    return best_value, step,best_board
        
boards = []
solved_steps = []
unsolved_steps = []
solved = 0
failed = 0
for _ in range(50):
    board = [random.randint(0, 7) for _ in range(8)]
    attacking_pairs,steps,goal_board = steepest_fucntion(board)
    print(f"--------------------------Board number {_+1}-------------------------------------------")
    print(f"{board}")
    if attacking_pairs==0:
        print(f"Number of steps:{steps},Number of attacking_pairs: {attacking_pairs},status:Solved")
        solved_steps.append(steps)
        solved+=1
    else:
        print(f"Number of steps:{steps},Number of attacking_pairs: {attacking_pairs},status:Failed")
        unsolved_steps.append(steps)
        failed+=1
    print("Goal Board")
    print(goal_board)
print("---------------------------------------------------------------------------------------")

print(f"Number of times sovled {solved}/50")
print(f"Number of times failed {failed}/50")

if solved_steps:
    print("Avg steps to get the board solved", statistics.mean(solved_steps))
    print(f"Max steps taken to solve {max(solved_steps)}")

else:
    print("No boards solved")

if unsolved_steps:
    print("Avg steps to get the board failed", statistics.mean(unsolved_steps))
    print(f"Max steps taken to failed {max(unsolved_steps)}")

else:
    print("No failed boards")
    

    





        