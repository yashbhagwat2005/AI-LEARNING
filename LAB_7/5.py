import random
import statistics
import math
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

def simulated_annealing(board):
    T = 100
    alpha = 0.95
    better_value = objective_function(board)
    better_board = board
    steps = 0
    while (T>0.1 and better_value>0):
        neighbours = get_neighbours(better_board)
        random_neighbour = random.choice(neighbours)
        random_value = objective_function(random_neighbour)
        if(better_value>random_value):
            better_value = random_value
            better_board = random_neighbour
            steps+=1
        else:
            E = random_value-better_value
            P = math.exp(-E/T)
            random_number = random.random()
            if (random_number<=P):
                better_value = random_value
                better_board = random_neighbour
            steps+=1
        T*=alpha
    return better_board,steps

boards = []
all_steps_restarts = []
goal_board = []
for _ in range(50):
    board = [random.randint(0, 7) for _ in range(8)]
    goal_board,steps = simulated_annealing(board)
    print(f"--------------------------Board number {_+1}-------------------------------------------")
    print(f"{board}")
    print(f"Number of total steps taken : {steps}")
    all_steps_restarts.append(steps)
    print("Goal board")
    print(f"{goal_board}")

print("---------------------------------------------------------------------------------------")

print(f"On everage how many steps takes : {statistics.mean(all_steps_restarts)} ")
print(f"Maximum number of steps takes {max(all_steps_restarts)}")
                


        
