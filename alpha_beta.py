def minimax_ab(board, depth, is_maximizing, alpha, beta):
    """
    MinMax with Alpha-Beta Pruning — same result, MUCH faster.
    
    Alpha-Beta adds two parameters that act as "cut-off" values:
        alpha → best value MAX can guarantee (starts at -infinity)
        beta  → best value MIN can guarantee (starts at +infinity)
    
    Key rule (The Pruning Condition):
        If alpha >= beta, we STOP and return immediately.
        Why? The current branch can never affect the final decision.
    
    Speedup:
        Best case: O(b^(d/2)) vs O(b^d) for plain MinMax
        That means we can look TWICE as deep in the same time!
    
    Args:
        board         (list) : Current game board.
        depth         (int)  : Current recursion depth.
        is_maximizing (bool) : True if AI's turn.
        alpha         (float): Best score MAX can guarantee.
        beta          (float): Best score MIN can guarantee.
    
    Returns:
        int: Best score from this state.
    """
    
    # BASE CASE: game is over, return the terminal utility score
    if is_terminal(board):
        return utility(board)
    
    if is_maximizing:
        # ── MAX PLAYER (AI) TURN with Alpha-Beta ──────────────
        best_score = float('-inf')
        
        for cell in get_empty_cells(board):
            board[cell] = 'O'                          # try move
            score = minimax_ab(board, depth+1, False, alpha, beta)
            board[cell] = ' '                          # undo
            
            best_score = max(best_score, score)
            alpha      = max(alpha, best_score)  # update alpha!
            
            # ✂️ PRUNING CHECK (Beta Cutoff):
            # If alpha >= beta, MIN already has a better option elsewhere.
            # This whole branch will be ignored by MIN, so STOP exploring!
            if alpha >= beta:
                break  # ✂️ PRUNE! Skip remaining siblings
        
        return best_score

    else:
        # ── MIN PLAYER (HUMAN) TURN with Alpha-Beta ───────────
        best_score = float('inf')
        
        for cell in get_empty_cells(board):
            board[cell] = 'X'                          # try move
            score = minimax_ab(board, depth+1, True, alpha, beta)
            board[cell] = ' '                          # undo
            
            best_score = min(best_score, score)
            beta       = min(beta, best_score)   # update beta!
            
            # ✂️ PRUNING CHECK (Alpha Cutoff):
            # If beta <= alpha, MAX already has a better option elsewhere.
            # This whole branch will be ignored by MAX, so STOP!
            if beta <= alpha:
                break  # ✂️ PRUNE! Skip remaining siblings
        
        return best_score


# To use Alpha-Beta, call with -inf and +inf initially:
def find_best_move_ab(board):
    """Find best AI move using Alpha-Beta pruned MinMax."""
    best_score = float('-inf')
    best_move  = None
    
    for cell in get_empty_cells(board):
        board[cell] = 'O'
        # Start alpha at -inf, beta at +inf — no pruning yet
        score = minimax_ab(board, 0, False,
                            float('-inf'), float('inf'))
        board[cell] = ' '
        
        if score > best_score:
            best_score = score
            best_move  = cell
    
    return best_move