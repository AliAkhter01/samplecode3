import math

# -------------------------
# GAME STATE (generic)
# -------------------------
class State:
    def __init__(self, board, player):
        self.board = board
        self.player = player  # 'X' or 'O'


# -------------------------
# GAME FUNCTIONS (YOU CHANGE THESE)
# -------------------------

def check_win(board, player):
    size = len(board)
    # Check Rows and Columns
    for i in range(size):
        if all(board[i][j] == player for j in range(size)): return True
        if all(board[j][i] == player for j in range(size)): return True
    
    # Check Diagonals
    if all(board[i][i] == player for i in range(size)): return True
    if all(board[i][size - 1 - i] == player for i in range(size)): return True
    
    return False
def get_moves(state):
    """Return all possible moves from current state"""
    moves = []
    for i in range(len(state.board)):
        for j in range(len(state.board)):
            if state.board[i][j] == ' ':
                moves.append((i, j))
    return moves


def apply_move(state, move):
    """Return new state after move"""
    new_board = [row[:] for row in state.board]
    i, j = move
    new_board[i][j] = state.player

    next_player = 'O' if state.player == 'X' else 'X'
    return State(new_board, next_player)


def is_terminal(state):
    """Check if game is over"""
    return check_win(state.board, 'X') or check_win(state.board, 'O') or no_moves(state.board)


def evaluate(state):
    """Score final state"""
    if check_win(state.board, 'X'):
        return 1
    elif check_win(state.board, 'O'):
        return -1
    else:
        return 0


# -------------------------
# MINIMAX (GENERIC CORE)
# -------------------------

def minimax(state, depth, maximizing):
    if depth == 0 or is_terminal(state):
        return evaluate(state)

    if maximizing:
        best = -math.inf
        for move in get_moves(state):
            new_state = apply_move(state, move)
            val = minimax(new_state, depth - 1, False)
            best = max(best, val)
        return best

    else:
        best = math.inf
        for move in get_moves(state):
            new_state = apply_move(state, move)
            val = minimax(new_state, depth - 1, True)
            best = min(best, val)
        return best
    
    
board = [[' ', ' ', ' '], 
            [' ', ' ', ' '], 
             [' ', ' ', ' ']]