from sliding_puzzle import SlidingPuzzle
import random

RANDOM_MOVES = 50  # measure of difficulty

def main():
    goal = SlidingPuzzle(4, 4)
    print('=== goal:')
    print(goal)
    
    board = random_moves(goal, RANDOM_MOVES) # make random moves to shuffle the board
    print('=== starting board:')
    print(board)
    solution, visited_boards = solve(board, goal)

    if solution:
        solution_path = get_solution_path(solution, visited_boards)
        print('===== solution_path:')
        for s in solution_path:
            print(s)
            print()
        print('SOLVED!')
    else:
        print('No solution found.')
        solution_path = None
    return solution_path


def random_moves(board, moves=100):
    """ Perform a series of random valid moves to shuffle the board. """
    for _ in range(moves):
        board = random.choice(board.get_childeren())
    return board

def get_solution_path(solution, visited_boards):
    """ Reconstruct the path from the initial board to the solution. """
    path = []
    current = solution
    while True:
        if not current:
            break
        path.append(current)
        current = visited_boards[current]
    path.reverse()
    return path

def solve(board, goal):
    """ Solve the sliding puzzle using breadth-first search. """
    visited_boards = {board: None}
    if board == goal:
        return board, visited_boards
    generation = [board]
    generation_count = 0
    while generation:
        print(f"Generation {generation_count}: {len(generation)} boards")
        next_generation = []
        for board in generation:
            for child in board.get_childeren():
                if child not in visited_boards:
                    visited_boards[child] = board
                    next_generation.append(child)
                    if child == goal:
                        return child, visited_boards
        generation = next_generation
        generation_count += 1
    print("No solution found.")
    return None, visited_boards

if __name__ == "__main__":
    solution_path = main()
    print('done')