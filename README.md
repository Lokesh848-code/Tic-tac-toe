# Tic-Tac-Toe AI Game

A complete implementation of Tic-Tac-Toe with an unbeatable AI opponent using the Minimax algorithm with Alpha-Beta Pruning.

## Overview

This project implements a classic Tic-Tac-Toe game where a human player competes against an AI agent. The AI uses the **Minimax algorithm with Alpha-Beta Pruning** to make optimal moves, making it theoretically unbeatable (best-case outcome for the human player is a draw).

## Features

- **Unbeatable AI**: Uses Minimax algorithm with Alpha-Beta Pruning optimization
- **Interactive CLI**: User-friendly command-line interface
- **Game State Management**: Tracks board state, validates moves, checks win conditions
- **Performance Metrics**: Shows number of positions evaluated by the AI
- **Replay Option**: Play multiple games in one session
- **Clear Board Visualization**: Easy-to-read board display with position indexes

## Algorithm Explanation

### Minimax Algorithm

The Minimax algorithm is a decision-making algorithm used in game theory. It works by:

1. **Exploring all possible future game states** from the current position
2. **Assigning scores** to terminal states:
   - AI wins: +10
   - Human wins: -10
   - Draw: 0

3. **Recursively evaluating** positions:
   - **Maximizing turns** (AI): Choose the move with the highest score
   - **Minimizing turns** (Human): Assume opponent chooses the move with the lowest score

### Alpha-Beta Pruning

Alpha-Beta Pruning is an optimization technique that:

1. **Reduces the search space** without missing optimal moves
2. **Maintains two bounds**:
   - **Alpha**: Best score the maximizer can guarantee
   - **Beta**: Best score the minimizer can guarantee

3. **Prunes branches** when alpha >= beta (they can't lead to better outcomes)

**Benefits**: Can reduce the number of nodes evaluated by ~90% compared to pure Minimax

## Game Rules

- **Board**: 3×3 grid with positions numbered 0-8
- **Players**: Human ('O') vs AI ('X')
- **Win Condition**: Three in a row (horizontally, vertically, or diagonally)
- **Draw**: When the board is full with no winner
- **Human goes first** in each game

## How to Run

### Requirements
- Python 3.6 or higher

### Execution

```bash
python tictactoe.py
```

### Gameplay

1. The game displays the board with position numbers (0-8)
2. You are prompted to enter your move (0-8)
3. The AI analyzes the position and makes its optimal move
4. The game continues until someone wins or it's a draw
5. You can play again or exit

### Example Session

```
==================================================
Welcome to Tic-Tac-Toe!
==================================================

You are 'O' and the AI is 'X'
The AI uses the Minimax algorithm - it's unbeatable!

Board positions (0-8):
 0 | 1 | 2
---+---+---
 3 | 4 | 5
---+---+---
 6 | 7 | 8


  |   |
---+---+---
  |   |
---+---+---
  |   |


Your turn!
Enter your move (0-8): 4

AI is thinking...
AI moved to position 0
(Evaluated 5362 positions)

...
```

## Code Structure

### Classes

#### `TicTacToe`
Manages the game board and game logic:
- `print_board()`: Display the current board
- `make_move()`: Place a piece on the board
- `check_winner()`: Check if a player has won
- `get_available_moves()`: List all valid moves
- `get_game_state()`: Get current game status

#### `AIPlayer`
Implements the Minimax algorithm with Alpha-Beta Pruning:
- `minimax()`: Core algorithm implementation
- `find_best_move()`: Find the optimal move for AI
- `evaluate()`: Score terminal game states

#### `GameController`
Manages the game flow and user interaction:
- `get_human_move()`: Get user input with validation
- `play_game()`: Main game loop
- `run()`: Handle multiple game sessions

## Algorithm Complexity

### Time Complexity
- **Pure Minimax**: O(b^d) where b is branching factor (~9) and d is depth (~9)
- **With Alpha-Beta Pruning**: O(b^(d/2)) in best case, still O(b^d) in worst case
- **Practical**: Computer can evaluate all moves in milliseconds

### Space Complexity
- O(d) for the recursion stack depth

## Game Outcomes

With optimal play from both sides:
- **Perfect AI + Random Human**: AI wins or draws
- **Perfect AI + Perfect Human**: Draw (inevitable result)
- **Drawing Strategy**: If you don't know optimal play, the best you can achieve is a draw

## Strategy Tips for Humans

1. **Center is strong**: Position 4 (center) is the most valuable
2. **Corners matter**: Positions 0, 2, 6, 8 give more winning possibilities
3. **Block threats**: Always prevent the AI from completing three in a row
4. **Create forks**: Try to create two winning threats simultaneously

## Performance Notes

- **Move evaluation**: Typically evaluates 1,000-10,000 positions per move
- **Response time**: Near-instantaneous on modern computers
- **Optimization**: Alpha-Beta Pruning reduces nodes evaluated by ~70-90%

## Future Enhancements

- GUI version using Tkinter or PyGame
- Difficulty levels (Easy: Random moves, Medium: Lookahead 4 moves, Hard: Full Minimax)
- Machine learning approach (Neural Networks)
- Larger board support (Connect 4, 5-in-a-row)
- Network multiplayer support
- Game statistics and analytics

## License

This project is provided as-is for educational purposes.

## Author Notes

This implementation demonstrates:
- Game tree search algorithms
- Alpha-Beta Pruning optimization
- Recursive algorithm design
- Python game development patterns
- Clean code architecture with separation of concerns
