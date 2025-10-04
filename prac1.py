#A.Write a program to implement breadth first search algorithm
"""import collections
graph = {
    'A': {'B', 'C'},
    'B': {'A', 'D', 'E'},
    'C': {'A', 'F'},
    'D': {'B'},
    'E': {'B', 'F'},
    'F': {'C', 'E'}
}
def bfs(graph, start_node, goal_node):
    
    queue = collections.deque([start_node])

    
    visited = {start_node}

    parent_map = {start_node: None}

    print(f"Starting BFS from {start_node} to find {goal_node}...")
    print(f"Initial Queue: {list(queue)}")

    while queue:
      
        current_node = queue.popleft()
        print(f"\n---> Exploring Node: {current_node}")

       
        if current_node == goal_node:
            print(f"Goal node '{goal_node}' found!")
            
            path = []
            node = goal_node
            while node is not None:
                path.append(node)
                node = parent_map[node]
            
            return path[::-1]

       
        for neighbor in graph.get(current_node, set()):
            if neighbor not in visited:
                visited.add(neighbor)
                parent_map[neighbor] = current_node 
                queue.append(neighbor)              
                print(f"    - Added neighbor '{neighbor}'. New Queue: {list(queue)}")
            else:
                print(f"    - Neighbor '{neighbor}' already visited. Skipping.")

    
    return "Goal node not reachable."


start_node = 'A'
goal_node = 'F'
result_path = bfs(graph, start_node, goal_node)

print("\n" + "="*50)
print(f"BFS Result: Path from '{start_node}' to '{goal_node}'")
print(f"Final Path: {result_path}")
print("="*50)

"""
#B.Write a program to implement depth first search algorithm.
"""graph = {
    'A': {'B', 'C'},
    'B': {'A', 'D', 'E'},
    'C': {'A', 'F'},
    'D': {'B'},
    'E': {'B', 'F'},
    'F': {'C', 'E'}
}

def dfs(graph, start_node, goal_node):
  
    
    stack = [start_node]

    
    visited = {start_node}

    
    parent_map = {start_node: None}

    print(f"Starting DFS from {start_node} to find {goal_node}...")
    print(f"Initial Stack: {stack}")

    while stack:
       
        current_node = stack.pop()
        print(f"\n---> Exploring Node (Popped): {current_node}")

       
        if current_node == goal_node:
            print(f"Goal node '{goal_node}' found!")
            
            path = []
            node = goal_node
            while node is not None:
                path.append(node)
                node = parent_map[node]
        
            return path[::-1]

       
        for neighbor in sorted(graph.get(current_node, set()), reverse=True):
            if neighbor not in visited:
                visited.add(neighbor)
                parent_map[neighbor] = current_node 
                stack.append(neighbor)              
                print(f"    - Added neighbor '{neighbor}'. New Stack: {stack}")
            else:
                print(f"    - Neighbor '{neighbor}' already visited. Skipping.")

    
    return "Goal node not reachable."


start_node = 'A'
goal_node = 'F'
result_path = dfs(graph, start_node, goal_node)

print("\n" + "="*50)
print(f"DFS Result: Path from '{start_node}' to '{goal_node}'")
print(f"A Path Found: {result_path}")
print("="*50)

"""
#practical 2
#A. Write a program to simulate the 4-Queen / N-Queen problem.
"""
def solve_n_queens(N, row=0, queens_cols=[]):
    
   
    if row == N:
        print_solution(N, queens_cols)
        return

    
    for col in range(N):
       
        if is_safe(row, col, queens_cols):
            
            solve_n_queens(N, row + 1, queens_cols + [col])

def is_safe(current_row, current_col, placed_queens_cols):
    
    for previous_row, previous_col in enumerate(placed_queens_cols):
       
        if previous_col == current_col:
            return False

    
        if abs(previous_row - current_row) == abs(previous_col - current_col):
            return False

    return True

def print_solution(N, queens_cols):
    
    print("--- Solution Found ---")
    
    for row_index, col_index in enumerate(queens_cols):
        
        row_output = ""
        for c in range(N):
            if c == col_index:
                row_output += "Q "
            else:
                row_output += ". "
        print(row_output.strip())
    print("\n")



N = 4  
print(f"Finding all solutions for the {N}-Queen Problem...\n")
solve_n_queens(N)
"""
#B. Write a program to solve tower of Hanoi problem.
"""   
def tower_of_hanoi(n, source, auxiliary, destination):

    
   
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return

    
    tower_of_hanoi(n - 1, source, destination, auxiliary)

    
    print(f"Move disk {n} from {source} to {destination}")

    
    tower_of_hanoi(n - 1, auxiliary, source, destination)


N_DISKS = 3
print(f"Solving the Tower of Hanoi for N = {N_DISKS} disks:\n")

tower_of_hanoi(N_DISKS, 'A', 'B', 'C')
"""
 #practical 3
 #A. Write a program to implement alpha beta search.
""" 
import math

pruned_count = 0
current_node_index = 0

game_tree = [
    [[5, 1, 2], [8, -8, -9]],
    [[9, 4, 5], [-3, 4, 3]]
]

def minimax_alpha_beta(node, depth, alpha, beta, is_max_turn):
    global pruned_count, current_node_index

    if not isinstance(node, list):
        print(f"  [Depth {depth}, Node {current_node_index}] Leaf Score: {node}")
        return node

    if is_max_turn:
        max_eval = -math.inf
        print(f"[Depth {depth}] MAX Player's Turn. Evaluating branch...")

        for child in node:
            current_node_index += 1
            evaluation = minimax_alpha_beta(child, depth + 1, alpha, beta, False)

            max_eval = max(max_eval, evaluation)
            alpha = max(alpha, max_eval)

            if beta <= alpha:
                pruned_count += 1
                print(f"  [PRUNE!] Beta ({beta}) <= Alpha ({alpha}). Pruning remaining children in this branch.")
                break

        return max_eval

    else:
        min_eval = math.inf
        print(f"[Depth {depth}] MIN Player's Turn. Evaluating branch...")

        for child in node:
            current_node_index += 1
            evaluation = minimax_alpha_beta(child, depth + 1, alpha, beta, True)

            min_eval = min(min_eval, evaluation)
            beta = min(beta, min_eval)

            if beta <= alpha:
                pruned_count += 1
                print(f"  [PRUNE!] Beta ({beta}) <= Alpha ({alpha}). Pruning remaining children in this branch.")
                break

        return min_eval

def alpha_beta_search(tree):
    global pruned_count, current_node_index
    pruned_count = 0
    current_node_index = 0

    initial_alpha = -math.inf
    initial_beta = math.inf

    optimal_value = minimax_alpha_beta(
        node=tree,
        depth=0,
        alpha=initial_alpha,
        beta=initial_beta,
        is_max_turn=True
    )

    print("\n" + "="*40)
    print("ALPHA-BETA SEARCH RESULTS")
    print(f"Optimal Value (Root): {optimal_value}")
    print(f"Total Times Pruned: {pruned_count}")
    print("="*40)
    return optimal_value, pruned_count

alpha_beta_search(game_tree)
"""
#B. Write a program for Hill Climbing problems.
"""
import random

graph = {
    'S': ['A', 'B'],
    'A': ['C', 'D'],
    'B': ['E'],
    'C': ['G'],
    'D': ['G'],
    'E': ['G'],
    'G': []
}

heuristic = {
    'S': 6,
    'A': 4,
    'B': 3,
    'C': 2,
    'D': 1,
    'E': 2,
    'G': 0
}

def hill_climbing(start, goal):
    current = start
    path = [current]

    while current != goal:
        neighbors = graph[current]
        if not neighbors:
            print("No solution found!")
            return path

        next_node = min(neighbors, key=lambda n: heuristic[n])

        if heuristic[next_node] >= heuristic[current]:
            print("Stuck at local optimum!")
            return path

        current = next_node
        path.append(current)

    return path

solution = hill_climbing('S', 'G')
print("Path found:", solution)
"""
#practical 4
#A. Write a program to implement A* algorithm.
"""
import heapq
import math

graph = {
    'S': {'A': 4, 'C': 3},
    'A': {'B': 5, 'F': 12},
    'B': {'E': 10, 'D': 7},
    'C': {'E': 2},
    'D': {'E': 2, 'G': 5},
    'E': {'D': 2, 'G': 5},
    'F': {'G': 16},
    'G': {}
}

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    queue = [(0, start)]

    while queue:
        current_distance, current_node = heapq.heappop(queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(queue, (distance, neighbor))

    return distances

shortest_distances = dijkstra(graph, 'S')
print("Shortest distances from S:")
for node, distance in sorted(shortest_distances.items()):
    if distance != float('inf'):
        print(f"{node}: {distance}")
"""
#practical 5
#A. Design the simulation of tic – tac – toe game using min-max algorithm.
"""
import math

board = [' ' for _ in range(9)]


def print_board():
    for row in [board[i*3:(i+1)*3] for i in range(3)]:
        print('| ' + ' | '.join(row) + ' |')


def is_winner(player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  
        [0, 4, 8], [2, 4, 6]              
    ]
    return any(all(board[i] == player for i in condition) for condition in win_conditions)


def is_draw():
    return ' ' not in board


def available_moves():
    return [i for i, spot in enumerate(board) if spot == ' ']


def minimax(is_maximizing):
    if is_winner('O'):
        return 1
    elif is_winner('X'):
        return -1
    elif is_draw():
        return 0

    if is_maximizing:
        best_score = -math.inf
        for move in available_moves():
            board[move] = 'O'
            score = minimax(False)
            board[move] = ' '
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for move in available_moves():
            board[move] = 'X'
            score = minimax(True)
            board[move] = ' '
            best_score = min(score, best_score)
        return best_score


def ai_move():
    best_score = -math.inf
    best_move = None
    for move in available_moves():
        board[move] = 'O'
        score = minimax(False)
        board[move] = ' '
        if score > best_score:
            best_score = score
            best_move = move
    board[best_move] = 'O'


def human_move():
    move = -1
    while move not in available_moves():
        try:
            move = int(input("Enter your move (0-8): "))
        except ValueError:
            continue
    board[move] = 'X'


def play_game():
    print("Welcome to Tic-Tac-Toe!")
    print_board()

    while True:
        human_move()
        print_board()
        if is_winner('X'):
            print("You win!")
            break
        if is_draw():
            print("It's a draw!")
            break

        print("AI is making a move...")
        ai_move()
        print_board()
        if is_winner('O'):
            print("AI wins!")
            break
        if is_draw():
            print("It's a draw!")
            break


play_game()
"""
#B. Shuffle deck of cards
"""
import random

suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']

deck = [f'{rank} of {suit}' for suit in suits for rank in ranks]

print("Original deck:")
print(deck)

random.shuffle(deck)

print("\nShuffled deck:")
print(deck)
"""
#practical 7
#A. Solve constraint satisfaction problem.
"""
variables = ['WA', 'NT', 'SA', 'Q', 'NSW', 'V', 'T']
domains = {var: ['Red', 'Green', 'Blue'] for var in variables}

neighbors = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q': ['NT', 'SA', 'NSW'],
    'NSW': ['SA', 'Q', 'V'],
    'V': ['SA', 'NSW'],
    'T': []
}

# Check if the value assignment is valid
def is_valid(var, value, assignment):
    for neighbor in neighbors[var]:
        if neighbor in assignment and assignment[neighbor] == value:
            return False
    return True

# Backtracking search algorithm
def backtrack(assignment):
    if len(assignment) == len(variables):
        return assignment

    # Select an unassigned variable
    unassigned = [v for v in variables if v not in assignment]
    var = unassigned[0]

    for value in domains[var]:
        if is_valid(var, value, assignment):
            assignment[var] = value
            result = backtrack(assignment)
            if result:
                return result
            del assignment[var]  # backtrack

    return None

# Solve the CSP
solution = backtrack({})

# Print the solution
if solution:
    print("Solution to the Map Coloring CSP:")
    for region in variables:
        print(f"{region}: {solution[region]}")
else:
    print("No solution found.")
"""
#practical 8,9,10 baki hai


