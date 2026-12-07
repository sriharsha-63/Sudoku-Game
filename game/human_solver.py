# Finds all possible candidates for a given empty cell in the sudoku board
def get_candidates(board, row, col):
    if board[row][col] != 0:
        return set()
    candidates = set(range(1, 10))
    for j in range(9):
        candidates.discard(board[row][j])
    for i in range(9):
        candidates.discard(board[i][col])
    x = 3 * (row // 3)
    y = 3 * (col // 3)
    for i in range(x, x + 3):
        for j in range(y, y + 3):
            candidates.discard(board[i][j])
    return candidates

# Finds all possible candidates for each empty cell in the sudoku board
def get_candidates_board(board):
    candidates = [[set() for _ in range(9)] for _ in range(9)]
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                candidates[i][j] = get_candidates(board, i, j)
    return candidates

# Updates the candidates for all empty cells in the sudoku board after a number is placed in a specific cell
# Helper function for naked_single, hidden_single functions
def update_candidates(candidates, row, col, num):
    for i in range(9):
        candidates[row][i].discard(num)
        candidates[i][col].discard(num)
    x = 3 * (row // 3)
    y = 3 * (col // 3)
    for i in range(x, x + 3):
        for j in range(y, y + 3):
            candidates[i][j].discard(num)  

# Fills the cells that have only one possible candidate
def naked_single(board, candidates):
    changed = False
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0 and len(candidates[i][j]) == 1:
                num = candidates[i][j].pop()
                board[i][j] = num
                update_candidates(candidates, i, j, num)
                changed = True
    return changed

# Helper function for hidden_single function
def check_hidden_single(board, candidates, cells):
    changed = False
    for num in range(1, 10):
        positions = []
        for row, col in cells:
            if board[row][col] == 0 and num in candidates[row][col]:
                positions.append((row, col))
        if len(positions) == 1:
            row, col = positions[0]
            board[row][col] = num
            candidates[row][col].clear()
            update_candidates(candidates, row, col, num)
            changed = True
    return changed

# Fills a number when it has only one possible position in a row, column or 3x3 box
def hidden_single(board, candidates):
    changed = False
    for i in range(9):
        cells = [(i, j) for j in range(9)]
        if check_hidden_single(board, candidates, cells):
            changed = True
    for j in range(9):
        cells = [(i, j) for i in range(9)]
        if check_hidden_single(board, candidates, cells):
            changed = True
    for x in range(0, 9, 3):
        for y in range(0, 9, 3):
            cells = []
            for i in range(x, x + 3):
                for j in range(y, y + 3):
                    cells.append((i, j))
            if check_hidden_single(board, candidates, cells):
                changed = True
    return changed 

# Helper function for naked_pair function
def check_naked_pair(board, candidates, cells):
    changed = False
    pairs = {}
    for row, col in cells:
        if board[row][col] == 0 and len(candidates[row][col]) == 2:
            pair = frozenset(candidates[row][col])
            if pair in pairs:
                pairs[pair].append((row, col))
            else:
                pairs[pair] = [(row, col)]
    for pair, positions in pairs.items():
        if len(positions) == 2:
            for row, col in cells:
                if (row, col) not in positions and board[row][col] == 0:
                    if candidates[row][col] & pair:
                        candidates[row][col] -= pair
                        changed = True
    return changed

# Eliminate a pair of candidates from other cells in the unit when the same two candidates occupy exactly two cells in a unit. A unit can be a row, column or 3x3 box.
def naked_pair(board, candidates):
    changed = False
    for i in range(9):
        cells = [(i, j) for j in range(9)]
        if check_naked_pair(board, candidates, cells):
            changed = True
    for j in range(9):
        cells = [(i, j) for i in range(9)]
        if check_naked_pair(board, candidates, cells):
            changed = True
    for x in range(0, 9, 3):
        for y in range(0, 9, 3):
            cells = []
            for i in range(x, x + 3):
                for j in range(y, y + 3):
                    cells.append((i, j))
            if check_naked_pair(board, candidates, cells):
                changed = True
    return changed

# Helper function for hidden_pair function
def check_hidden_pair(board, candidates, cells):
    changed = False
    positions = {}
    for row, col in cells:
        if board[row][col] == 0:
            for num in candidates[row][col]:
                if num in positions:
                    positions[num].append((row, col))
                else:
                    positions[num] = [(row, col)]
    for num1 in range(1, 10):
        if num1 not in positions or len(positions[num1]) != 2:
            continue
        for num2 in range(num1 + 1, 10):
            if num2 in positions and positions[num1] == positions[num2]:
                for row, col in positions[num1]:
                    pair = {num1, num2}
                    if candidates[row][col] != pair:
                        candidates[row][col] = pair.copy()
                        changed = True
    return changed

# Eliminate all other candidates from two cells when the same two numbers can appear only in those two cells of a unit. A unit can be a row, column or 3x3 box.
def hidden_pair(board, candidates):
    changed = False
    for i in range(9):
        cells = [(i, j) for j in range(9)]
        if check_hidden_pair(board, candidates, cells):
            changed = True
    for j in range(9):
        cells = [(i, j) for i in range(9)]
        if check_hidden_pair(board, candidates, cells):
            changed = True
    for x in range(0, 9, 3):
        for y in range(0, 9, 3):
            cells = []
            for i in range(x, x + 3):
                for j in range(y, y + 3):
                    cells.append((i, j))
            if check_hidden_pair(board, candidates, cells):
                changed = True
    return changed

# Helper function for pointing_pair function
def check_pointing_pair(board, candidates, cells):
    changed = False
    for num in range(1, 10):
        positions = []
        for row, col in cells:
            if board[row][col] == 0 and num in candidates[row][col]:
                positions.append((row, col))
        if len(positions) < 2 or len(positions) > 3:
            continue
        if len(set(row for row, col in positions)) == 1:
            row = positions[0][0]
            for col in range(9):
                if (row, col) not in cells and board[row][col] == 0:
                    if num in candidates[row][col]:
                        candidates[row][col].discard(num)
                        changed = True
        if len(set(col for row, col in positions)) == 1:
            col = positions[0][1]
            for row in range(9):
                if (row, col) not in cells and board[row][col] == 0:
                    if num in candidates[row][col]:
                        candidates[row][col].discard(num)
                        changed = True
    return changed

# Eliminate a candidate from a row or column when all its possible positions in a 3x3 box are confined to that row or column.
def pointing_pair(board, candidates):
    changed = False
    for x in range(0, 9, 3):
        for y in range(0, 9, 3):
            cells = []
            for i in range(x, x + 3):
                for j in range(y, y + 3):
                    cells.append((i, j))
            if check_pointing_pair(board, candidates, cells):
                changed = True
    return changed

# Helper function for x_wing function
def check_x_wing(board, candidates, is_row, num):
    changed = False
    positions = {}
    for i in range(9):
        cells = []
        for j in range(9):
            row, col = (i, j) if is_row else (j, i)
            if board[row][col] == 0 and num in candidates[row][col]:
                cells.append(j)
        if len(cells) == 2:
            positions[i] = cells
    for i in positions:
        for j in positions:
            if i>=j:
                continue
            if positions[i] == positions[j]:
                for k in range(9):
                    if k != i and k != j:
                        for col in positions[i]:
                            row, c = (k, col) if is_row else (col, k)
                            if board[row][c] == 0 and num in candidates[row][c]:
                                candidates[row][c].discard(num)
                                changed = True
    return changed

# Eliminate candidates from other rows or columns when two rows or columns have the same two candidate positions for a number
def x_wing(board, candidates):
    changed = False
    for num in range(1, 10):
        if check_x_wing(board, candidates, True, num):
            changed = True
        if check_x_wing(board, candidates, False, num):
            changed = True
    return changed

def logical_solve(board):
    candidates = get_candidates_board(board)
    techniques_used = set()
    while True:
        changed = False
        if naked_single(board, candidates):
            changed = True
            techniques_used.add("Naked Single")
        if hidden_single(board, candidates):
            changed = True
            techniques_used.add("Hidden Single")
        if naked_pair(board, candidates):
            changed = True
            techniques_used.add("Naked Pair")
        if hidden_pair(board, candidates):
            changed = True
            techniques_used.add("Hidden Pair")
        if pointing_pair(board, candidates):
            changed = True
            techniques_used.add("Pointing Pair")
        if x_wing(board, candidates):
            changed = True
            techniques_used.add("X-Wing")
        if not changed:
            break
    solved = all(board[i][j] != 0 for i in range(9) for j in range(9))
    return solved, techniques_used