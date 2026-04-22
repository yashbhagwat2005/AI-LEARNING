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

def first_choice(board):
    steps = 0
    better_board = board
    better_value = objective_function(board)
    while (True):
        neighbours = get_neighbours(better_board)
        found_better = False
        random.shuffle(neighbours)
        for i in neighbours:
            if objective_function(i) < better_value:
                better_board = i
                better_value = objective_function(i)
                found_better = True
                steps+=1
                break
        if (found_better==False):
            break
    return better_value,steps,better_board

def random_restart(board):
    total_steps_restarts = 0
    while True:
        value,steps,board = first_choice(board)
        total_steps_restarts+=steps
        if(value==0):
            return total_steps_restarts,board
        new_board = []
        for _ in range(len(board)):
            new_board.append(random.randint(0,7))
        board = new_board


boards = []
all_steps_restarts = []
goal_board = []
for _ in range(50):
    board = [random.randint(0, 7) for _ in range(8)]
    total_steps_restarts,goal_board = random_restart(board)
    print(f"--------------------------Board number {_+1}-------------------------------------------")
    print(f"{board}")
    print(f"Number of total steps taken : {total_steps_restarts}")
    all_steps_restarts.append(total_steps_restarts)
    print("Goal board")
    print(f"{goal_board}")

print("---------------------------------------------------------------------------------------")

print(f"On everage how many steps takes : {statistics.mean(all_steps_restarts)} ")
print(f"Maximum number of steps takes {max(all_steps_restarts)}")
    