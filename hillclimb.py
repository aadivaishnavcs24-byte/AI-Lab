import random

def calculate_cost(board, n):
    cost = 0
    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                cost += 1
    return cost

def random_board(n):
    return [random.randint(0, n - 1) for _ in range(n)]

def get_neighbors(board, n):
    neighbors = []
    for col in range(n):
        for row in range(n):
            if board[col] != row:
                new_board = board.copy()
                new_board[col] = row
                neighbors.append(new_board)
    return neighbors

def display_board(board, n):
    print("\nChessboard:")
    for row in range(n):
        for col in range(n):
            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()

def n_queens(n):
    if n < 1:
        print("Invalid input")
        return
    board = random_board(n)
    cost = calculate_cost(board, n)
    while True:
        if cost == 0:
            print("\nSolution Found!")
            display_board(board, n)
            print("Number of attacking pairs:", cost)
            return
        neighbors = get_neighbors(board, n)
        best_board = min(neighbors,
                         key=lambda x: calculate_cost(x, n))
        best_cost = calculate_cost(best_board, n)
        if best_cost < cost:
            board = best_board
            cost = best_cost
        else:
            print("Local minimum reached. Restarting...")
            board = random_board(n)
            cost = calculate_cost(board, n)

n = int(input("Enter number of queens: "))
n_queens(n)
