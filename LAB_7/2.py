import random
import statistics
def objective_function(board):
    score = 0
    for i in range(len(board)):
        for j in range (i+1,len(board)):
            if i!=j:
                #same row
                if (board[i]==board[j]):
                    score+=1
                #same diagnol
                elif(abs(board[i]-board[j])==abs(i-j)):
                    score+=1
    return score

def get_neighbours(board):
    neighbours = []
    for i in range (len(board)):
        for j in range (len(board)):
            new_board = board.copy()
            if(board[i]!=j):
                new_board[i] = j
                neighbours.append(new_board)
    return neighbours


def stochastic_hill_climbing(board):
    steps = 0
    best_value= objective_function(board)
    best_board = board
    while (True):
        better_neighbours = []

        Flag = False
        neighbours = get_neighbours(best_board)
        for i in neighbours:
            value = objective_function(i)
            if (value<best_value):
                better_neighbours.append(i)
                Flag = True
        if (Flag==False):
            break
        random_neighbour = random.choice(better_neighbours)
        best_board = random_neighbour
        best_value = objective_function(best_board)
        steps+=1
    return best_value,steps,best_board
boards = []
solved_steps = []
unsolved_steps = []
solved = 0
failed = 0
for _ in range(50):
    board = [random.randint(0, 7) for _ in range(8)]
    attacking_pairs,steps,goal_board = stochastic_hill_climbing(board)
    print(f"--------------------------Board number {_+1}-------------------------------------------")
    print(f"{board}")
    if attacking_pairs==0:
        print(f"Number of steps:{steps},Number of attacking_pairs: {attacking_pairs},status:Solved")
        solved+=1
        solved_steps.append(steps)
    else:
        print(f"Number of steps:{steps},Number of attacking_pairs: {attacking_pairs},status:Failed")
        failed+=1
        unsolved_steps.append(steps)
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
    print(f"Max steps taken to fail {max(unsolved_steps)}")

else:
    print("No failed boards")

    
            

    
        