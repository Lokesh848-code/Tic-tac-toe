# Technical Documentation: Minimax Algorithm with Alpha-Beta Pruning

## Table of Contents
1. [Minimax Algorithm](#minimax-algorithm)
2. [Alpha-Beta Pruning](#alpha-beta-pruning)
3. [Implementation Details](#implementation-details)
4. [Performance Analysis](#performance-analysis)
5. [Example Walkthrough](#example-walkthrough)

---

## Minimax Algorithm

### Definition

Minimax is a recursive algorithm used in decision-making and game theory that minimizes the possible loss for a worst-case scenario. It assumes both players play optimally.

### Core Principle

```
If it's my turn (Maximizing):
    Choose the move that gives me the highest score

If it's opponent's turn (Minimizing):
    Assume they will choose the move that gives me the lowest score
```

### Algorithm Pseudo-code

```python
function minimax(position, depth, isMaximizing):
    if position is terminal state:
        return score(position)

    if isMaximizing:
        maxScore = -infinity
        for each possible move:
            score = minimax(next_position, depth+1, false)
            maxScore = max(maxScore, score)
        return maxScore
    else:
        minScore = +infinity
        for each possible move:
            score = minimax(next_position, depth+1, true)
            minScore = min(minScore, score)
        return minScore
```

### Properties

- **Optimal**: Always finds the optimal move assuming opponent plays perfectly
- **Complete**: Will explore entire game tree
- **Deterministic**: Same position always produces same move
- **Slow**: Explores exponential number of states

### Scoring System for Tic-Tac-Toe

```
AI Win: +10
Draw:    0
AI Loss: -10

The depth is subtracted from AI wins and added to AI losses to prefer faster wins
and slower losses (if available).
```

---

## Alpha-Beta Pruning

### Problem with Pure Minimax

Pure Minimax evaluates ALL possible game states, which is computationally expensive:
- Tic-Tac-Toe initial position: ~5,362 nodes evaluated
- Chess: ~10^120 nodes (impossible to evaluate completely)

### Solution: Alpha-Beta Pruning

This technique eliminates ("prunes") branches that cannot possibly influence the final decision.

### Core Concepts

#### Alpha (α)
- **Definition**: The best (maximum) score the maximizer can guarantee so far
- **Initial value**: -∞
- **Updated**: When maximizing node finds a better score
- **Purpose**: If minimizer finds a score ≤ α, we can prune

#### Beta (β)
- **Definition**: The best (minimum) score the minimizer can guarantee so far
- **Initial value**: +∞
- **Updated**: When minimizing node finds a better score
- **Purpose**: If maximizer finds a score ≥ β, we can prune

### Pruning Condition

```
If alpha >= beta:
    PRUNE - Stop evaluating remaining moves at this node

This is because:
- Maximizer already found a move worth >= beta elsewhere
- So opponent will never choose this branch
```

### Algorithm Pseudo-code with Alpha-Beta

```python
function minimax(position, depth, isMaximizing, alpha, beta):
    if position is terminal state:
        return score(position)

    if isMaximizing:
        maxScore = -infinity
        for each possible move:
            score = minimax(child, depth+1, false, alpha, beta)
            maxScore = max(maxScore, score)
            alpha = max(alpha, score)
            if beta <= alpha:
                break  # BETA CUTOFF - Prune remaining branches
        return maxScore
    else:
        minScore = +infinity
        for each possible move:
            score = minimax(child, depth+1, true, alpha, beta)
            minScore = min(minScore, score)
            beta = min(beta, score)
            if beta <= alpha:
                break  # ALPHA CUTOFF - Prune remaining branches
        return minScore
```

### Effectiveness

**Average Case**: Reduces nodes from O(b^d) to O(b^(d/2))
- For Tic-Tac-Toe: ~5,362 → ~1,000-2,000 nodes (50-70% reduction)

**Best Case**: O(b^(d/2))
- Happens when moves are sorted optimally

**Worst Case**: O(b^d)
- Happens when moves are sorted pessimally

---

## Implementation Details

### Game State Representation

```python
# Board as list of 9 elements
# 0 | 1 | 2
# ---------
# 3 | 4 | 5
# ---------
# 6 | 7 | 8

board = [' ', ' ', ' ', ' ', 'X', ' ', ' ', ' ', ' ']
```

### Win Conditions (8 combinations)

```python
win_combinations = [
    [0, 1, 2],  # Top row
    [3, 4, 5],  # Middle row
    [6, 7, 8],  # Bottom row
    [0, 3, 6],  # Left column
    [1, 4, 7],  # Middle column
    [2, 5, 8],  # Right column
    [0, 4, 8],  # Diagonal (top-left to bottom-right)
    [2, 4, 6]   # Diagonal (top-right to bottom-left)
]
```

### Move Generation

```python
def get_available_moves(board):
    return [i for i in range(9) if board[i] == ' ']

# Early in game: many moves (9, 8, 7...)
# Late in game: fewer moves (3, 2, 1, 0)
```

### Evaluation Function

```python
def evaluate(game_state):
    if AI won:
        return +10  # Positive for AI victory
    elif Human won:
        return -10  # Negative for human victory
    elif Draw:
        return 0    # Neutral for draw
```

---

## Performance Analysis

### Nodes Evaluated

The number of nodes evaluated depends on:
1. **Current game state**: Early moves evaluate fewer nodes
2. **Move ordering**: Better move ordering → more pruning
3. **Board position complexity**: Center control reduces options

### Example Evaluation Counts

```
AI's First Move (center):
- Pure Minimax: ~5,362 nodes
- With Alpha-Beta: ~1,000-1,500 nodes
- Pruning: ~70-80% reduction

AI's Second Move (after human play):
- Pure Minimax: ~2,000-3,000 nodes
- With Alpha-Beta: ~500-700 nodes
- Pruning: ~70-75% reduction

Later Moves:
- Nodes decrease as game progresses
- Fewer available moves to explore
```

### Response Time

On modern systems:
- Initial move: <1 second
- Middle game: <100ms
- End game: <50ms

### Memory Usage

- Recursion depth: Max 9 (full game tree height)
- Stack space: O(9) = O(1) for Tic-Tac-Toe
- Board copies: Not needed (we undo moves in place)

---

## Example Walkthrough

### Scenario: AI's First Move

**Board State**:
```
  |   |
---------
  | X |  (Assume human played center)
---------
  |   |
```

**Tree Evaluation**:

```
Root node (Maximizing - AI to move)
├─ Try move 0 (top-left)
│  └─ Score for position after [X at 0, O at ?]: Use minimax recursively
│     ├─ Each possible human response evaluated
│     ├─ Deep recursion until terminal state
│     └─ Alpha-Beta pruning removes branches
├─ Try move 1
│  └─ Similar recursive evaluation
│  └─ If score >= beta, prune remaining moves in human's turn
├─ Try move 2
│  └─ Similar
...
└─ Return best move (position 4 is optimal from strategic perspective)
```

### Why Center is Strong

From position 1 (center taken by human):
- Center controls 4 winning lines (row, column, 2 diagonals)
- Fewer positions available (8 instead of 9)
- Creates winning fork opportunities
- Limits opponent's strategic options

### Alpha-Beta Example

```
      MAX(α=-∞, β=∞)
      /      |      \
    A(4)    B(6)    C(5)

At node A: Score = 4
  α = max(-∞, 4) = 4

At node B: Score = 6
  α = max(4, 6) = 6

At node C: If we find score < α during evaluation,
  we know parent level can't use this branch
  If score >= 6 (beta) at any child, we can prune
  remaining siblings of that child
```

---

## Key Optimizations Used

1. **In-place board modifications**: make_move/undo_move avoid copying
2. **Early termination**: Stop evaluating if winning path found
3. **Move ordering**: Evaluate central moves first (statistically better)
4. **Terminal state detection**: Quick evaluation of leaf nodes

---

## References

- Shannon, Claude. "Programming a Computer for Playing Chess." (1950)
- Knuth, Donald & Moore, Ronald. "An analysis of alpha-beta pruning." (1975)
- Korf, Richard E. "Depth-first iterative-deepening: An optimal admissible tree search." (1985)
