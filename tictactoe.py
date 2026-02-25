"""
Tic-Tac-Toe Game with AI Agent using Minimax Algorithm with Alpha-Beta Pruning
The AI player is unbeatable using the Minimax algorithm.
"""

import sys
from typing import List, Tuple, Optional


class TicTacToe:
    """Game board and logic for Tic-Tac-Toe"""

    def __init__(self):
        """Initialize the game board"""
        self.board = [' ' for _ in range(9)]  # 3x3 board represented as a list
        self.human = 'O'
        self.ai = 'X'
        self.empty = ' '

    def print_board(self) -> None:
        """Display the current board state"""
        print("\n")
        print(f" {self.board[0]} | {self.board[1]} | {self.board[2]} ")
        print("---+---+---")
        print(f" {self.board[3]} | {self.board[4]} | {self.board[5]} ")
        print("---+---+---")
        print(f" {self.board[6]} | {self.board[7]} | {self.board[8]} ")
        print("\n")

    def print_board_indexes(self) -> None:
        """Display board with position indexes for player reference"""
        print("\nBoard positions (0-8):")
        print(" 0 | 1 | 2 ")
        print("---+---+---")
        print(" 3 | 4 | 5 ")
        print("---+---+---")
        print(" 6 | 7 | 8 ")
        print("\n")

    def is_board_full(self) -> bool:
        """Check if the board is full"""
        return ' ' not in self.board

    def is_valid_move(self, position: int) -> bool:
        """Check if a move is valid"""
        return 0 <= position <= 8 and self.board[position] == ' '

    def make_move(self, position: int, player: str) -> bool:
        """Make a move on the board"""
        if self.is_valid_move(position):
            self.board[position] = player
            return True
        return False

    def undo_move(self, position: int) -> None:
        """Undo a move (used for minimax algorithm)"""
        self.board[position] = ' '

    def get_available_moves(self) -> List[int]:
        """Get list of available positions"""
        return [i for i in range(9) if self.board[i] == ' ']

    def check_winner(self, player: str) -> bool:
        """Check if the given player has won"""
        win_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
            [0, 4, 8], [2, 4, 6]              # Diagonals
        ]

        for combo in win_combinations:
            if all(self.board[i] == player for i in combo):
                return True
        return False

    def get_game_state(self) -> str:
        """Get current game state: 'win', 'lose', 'draw', or 'ongoing'"""
        if self.check_winner(self.ai):
            return 'win'
        elif self.check_winner(self.human):
            return 'lose'
        elif self.is_board_full():
            return 'draw'
        else:
            return 'ongoing'


class AIPlayer:
    """AI player using Minimax algorithm with Alpha-Beta Pruning"""

    def __init__(self, game: TicTacToe):
        self.game = game
        self.max_depth = 9  # Maximum depth for minimax
        self.nodes_evaluated = 0

    def evaluate(self, state: str) -> int:
        """
        Evaluate the game state from AI's perspective
        Returns: 10 if AI wins, -10 if human wins, 0 for draw
        """
        if state == 'win':
            return 10
        elif state == 'lose':
            return -10
        else:  # draw or ongoing (shouldn't reach ongoing in leaf nodes)
            return 0

    def minimax(self, depth: int, is_maximizing: bool, alpha: int = -float('inf'),
                beta: int = float('inf')) -> int:
        """
        Minimax algorithm with Alpha-Beta Pruning

        Args:
            depth: Current depth in the game tree
            is_maximizing: True if this is a maximizing node (AI turn)
            alpha: Best value for maximizer so far
            beta: Best value for minimizer so far

        Returns: The best score for the current position
        """
        self.nodes_evaluated += 1
        game_state = self.game.get_game_state()

        # Terminal node evaluation
        if game_state != 'ongoing':
            return self.evaluate(game_state)

        # If no more moves available (shouldn't happen before game_state check)
        if depth == 0:
            return 0

        if is_maximizing:
            # AI's turn - try to maximize score
            max_eval = -float('inf')
            for move in self.game.get_available_moves():
                self.game.make_move(move, self.game.ai)
                eval_score = self.minimax(depth - 1, False, alpha, beta)
                self.game.undo_move(move)

                max_eval = max(max_eval, eval_score)
                alpha = max(alpha, eval_score)

                # Beta cutoff
                if beta <= alpha:
                    break

            return max_eval
        else:
            # Human's turn - try to minimize score
            min_eval = float('inf')
            for move in self.game.get_available_moves():
                self.game.make_move(move, self.game.human)
                eval_score = self.minimax(depth - 1, True, alpha, beta)
                self.game.undo_move(move)

                min_eval = min(min_eval, eval_score)
                beta = min(beta, eval_score)

                # Alpha cutoff
                if beta <= alpha:
                    break

            return min_eval

    def find_best_move(self) -> Optional[int]:
        """
        Find the best move for AI using minimax with alpha-beta pruning
        Returns: The best position to move (0-8) or None if no moves available
        """
        available_moves = self.game.get_available_moves()

        if not available_moves:
            return None

        best_move = None
        best_score = -float('inf')
        self.nodes_evaluated = 0

        for move in available_moves:
            self.game.make_move(move, self.game.ai)
            move_score = self.minimax(self.max_depth, False)
            self.game.undo_move(move)

            if move_score > best_score:
                best_score = move_score
                best_move = move

        return best_move


class GameController:
    """Main game controller and CLI interface"""

    def __init__(self):
        self.game = TicTacToe()
        self.ai = AIPlayer(self.game)
        self.game_over = False

    def get_human_move(self) -> int:
        """Get move from human player"""
        while True:
            try:
                move = int(input("Enter your move (0-8): "))
                if self.game.is_valid_move(move):
                    return move
                else:
                    print("Invalid move! That position is already taken or out of range.")
            except ValueError:
                print("Invalid input! Please enter a number between 0 and 8.")

    def play_game(self) -> None:
        """Main game loop"""
        print("=" * 50)
        print("Welcome to Tic-Tac-Toe!")
        print("=" * 50)
        print("\nYou are 'O' and the AI is 'X'")
        print("The AI uses the Minimax algorithm - it's unbeatable!")

        self.game.print_board_indexes()

        # Human goes first
        human_first = True

        while not self.game_over:
            self.game.print_board()

            if human_first:
                # Human's turn
                print("Your turn!")
                move = self.get_human_move()
                self.game.make_move(move, self.game.human)
                human_first = False
            else:
                # AI's turn
                print("AI is thinking...")
                move = self.ai.find_best_move()

                if move is not None:
                    self.game.make_move(move, self.game.ai)
                    print(f"AI moved to position {move}")
                    print(f"(Evaluated {self.ai.nodes_evaluated} positions)")

                human_first = True

            # Check game state
            state = self.game.get_game_state()
            if state == 'win':
                self.game.print_board()
                print("=" * 50)
                print("AI wins! (AI was unbeatable)")
                print("=" * 50)
                self.game_over = True
            elif state == 'lose':
                self.game.print_board()
                print("=" * 50)
                print("You win! (Congratulations!)")
                print("=" * 50)
                self.game_over = True
            elif state == 'draw':
                self.game.print_board()
                print("=" * 50)
                print("It's a draw!")
                print("=" * 50)
                self.game_over = True

    def run(self) -> None:
        """Run the game with option to play multiple times"""
        while True:
            self.play_game()

            play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
            if play_again not in ['yes', 'y']:
                print("\nThanks for playing! Goodbye!")
                break
            else:
                # Reset for new game
                self.game = TicTacToe()
                self.ai = AIPlayer(self.game)
                self.game_over = False


def main():
    """Entry point for the game"""
    controller = GameController()
    controller.run()


if __name__ == "__main__":
    main()
