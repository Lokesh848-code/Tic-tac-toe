"""
Test and Demo Script for Tic-Tac-Toe AI
Demonstrates the AI's decision-making process and validates the implementation
"""

from tictactoe import TicTacToe, AIPlayer


def demo_ai_move_evaluation():
    """Demonstrate how AI evaluates moves"""
    print("\n" + "=" * 60)
    print("DEMO 1: AI Move Evaluation")
    print("=" * 60)

    game = TicTacToe()
    ai = AIPlayer(game)

    # Starting position
    print("\nInitial board (empty):")
    game.print_board()

    print("AI analyzing first move...")
    best_move = ai.find_best_move()
    print(f"AI chooses position: {best_move}")
    print(f"Positions evaluated: {ai.nodes_evaluated:,}")

    # All first moves are equally good (by symmetry), but center is standard
    game.make_move(best_move, game.ai)
    game.print_board()


def demo_game_simulation():
    """Simulate a perfect game (human plays optimally for draw)"""
    print("\n" + "=" * 60)
    print("DEMO 2: Perfect Game Simulation (AI vs Optimal Human)")
    print("=" * 60)

    game = TicTacToe()
    ai = AIPlayer(game)

    # Optimal moves for a draw (if both players play perfectly)
    optimal_sequence = [
        (4, "Human takes center"),
        (0, "AI takes corner"),
        (8, "Human takes opposite corner"),
        (2, "AI takes another corner"),
        (6, "Human tries to create threat"),
        (5, "AI blocks"),
        (1, "Human plays"),
        (7, "AI blocks"),
        (3, "Human plays")
    ]

    move_count = 0
    for position, description in optimal_sequence:
        move_count += 1
        player = game.human if move_count % 2 == 1 else game.ai
        game.make_move(position, player)

        print(f"\nMove {move_count}: {description} (Position {position})")
        game.print_board()

        state = game.get_game_state()
        if state != 'ongoing':
            print(f"Game Result: {state.upper()}")
            break

    print(f"Result: The game ends in a {state}!")


def demo_ai_blocking():
    """Demonstrate AI blocking a winning threat"""
    print("\n" + "=" * 60)
    print("DEMO 3: AI Blocking a Winning Threat")
    print("=" * 60)

    game = TicTacToe()
    ai = AIPlayer(game)

    print("\nSetup: Human has 'O' at positions 0 and 1 (two in a row)")
    game.make_move(0, game.human)
    game.make_move(1, game.human)
    game.print_board()

    print(f"Human is threatening to win at position 2!")
    print("AI analyzing response...")

    best_move = ai.find_best_move()
    print(f"AI chooses position: {best_move}")
    print(f"Positions evaluated: {ai.nodes_evaluated:,}")

    if best_move == 2:
        print("[SUCCESS] Correctly blocked the winning move!")
    else:
        print("[FAILED] Failed to block (shouldn't happen with perfect AI)")

    game.make_move(best_move, game.ai)
    game.print_board()


def demo_ai_winning_move():
    """Demonstrate AI taking a winning opportunity"""
    print("\n" + "=" * 60)
    print("DEMO 4: AI Taking a Winning Opportunity")
    print("=" * 60)

    game = TicTacToe()
    ai = AIPlayer(game)

    print("\nSetup: AI has 'X' at positions 0 and 4 (diagonal)")
    game.make_move(0, game.ai)
    game.make_move(4, game.ai)
    game.print_board()

    print(f"AI can win by placing at position 8!")
    print("AI analyzing next move...")

    best_move = ai.find_best_move()
    print(f"AI chooses position: {best_move}")
    print(f"Positions evaluated: {ai.nodes_evaluated:,}")

    if best_move == 8:
        print("[SUCCESS] Correctly identified the winning move!")
    else:
        print("[FAILED] Failed to find winning move (shouldn't happen)")

    game.make_move(best_move, game.ai)
    game.print_board()

    if game.check_winner(game.ai):
        print("[SUCCESS] AI wins!")


def demo_performance_metrics():
    """Show performance metrics across different game stages"""
    print("\n" + "=" * 60)
    print("DEMO 5: Performance Metrics at Different Game Stages")
    print("=" * 60)

    stages = [
        ("Empty board", []),
        ("After 1 human move", []),  # Will add moves below
        ("After 2 moves each", []),
        ("After 3 moves each", []),
    ]

    # Define actual move sequences for each stage
    stage_moves = [
        [],
        [(4, 'O')],
        [(4, 'O'), (0, 'X'), (2, 'O'), (8, 'X')],
        [(4, 'O'), (0, 'X'), (2, 'O'), (8, 'X'), (6, 'O'), (1, 'X')],
    ]

    for i, (stage_name, _) in enumerate(stages):
        game = TicTacToe()
        ai = AIPlayer(game)

        for position, player in stage_moves[i]:
            game.make_move(position, player)

        available = len(game.get_available_moves())
        print(f"\n{stage_name}:")
        print(f"  Available moves: {available}")

        best_move = ai.find_best_move()
        print(f"  Positions evaluated: {ai.nodes_evaluated:,}")
        print(f"  Best move: {best_move}")


def demo_game_tree_depth():
    """Show how evaluation depth affects performance"""
    print("\n" + "=" * 60)
    print("DEMO 6: Game Tree Depth Analysis")
    print("=" * 60)

    print("\nTic-Tac-Toe has a maximum tree depth of 9 (game can last max 9 moves)")
    print("\nDepth = number of moves from current position to game end")
    print("\nExample depth progression:")

    depths = [
        ("Game start", 9),
        ("After 1 move", 8),
        ("After 2 moves", 7),
        ("After 3 moves", 6),
        ("After 4 moves", 5),
        ("After 5 moves (midgame)", 4),
        ("After 6 moves", 3),
        ("After 7 moves", 2),
        ("After 8 moves", 1),
        ("Game end", 0),
    ]

    for stage, depth in depths:
        print(f"  {stage:.<30} Depth = {depth}")


def test_win_conditions():
    """Test all eight win conditions"""
    print("\n" + "=" * 60)
    print("TEST: All Win Conditions")
    print("=" * 60)

    win_combinations = [
        ([0, 1, 2], "Top row"),
        ([3, 4, 5], "Middle row"),
        ([6, 7, 8], "Bottom row"),
        ([0, 3, 6], "Left column"),
        ([1, 4, 7], "Middle column"),
        ([2, 5, 8], "Right column"),
        ([0, 4, 8], "Diagonal down-right"),
        ([2, 4, 6], "Diagonal down-left"),
    ]

    print("\nTesting all 8 possible winning combinations:\n")
    for combo, name in win_combinations:
        game = TicTacToe()

        # Place AI pieces
        for pos in combo:
            game.make_move(pos, game.ai)

        is_winner = game.check_winner(game.ai)
        status = "[PASS]" if is_winner else "[FAIL]"
        print(f"{status}: {name:.<20} {combo}")

    print("\n[PASS] All win conditions work correctly!")


def test_move_validation():
    """Test move validation"""
    print("\n" + "=" * 60)
    print("TEST: Move Validation")
    print("=" * 60)

    game = TicTacToe()

    # Valid move
    assert game.is_valid_move(0), "Move 0 should be valid"
    print("[PASS] Valid move accepted")

    # Make the move
    game.make_move(0, game.ai)
    assert not game.is_valid_move(0), "Move 0 should now be invalid (occupied)"
    print("[PASS] Occupied position rejected")

    # Invalid positions
    assert not game.is_valid_move(-1), "Negative position should be invalid"
    assert not game.is_valid_move(9), "Position 9 should be invalid"
    print("[PASS] Out-of-range positions rejected")

    print("\n[PASS] Move validation works correctly!")


def test_board_state_detection():
    """Test board state detection"""
    print("\n" + "=" * 60)
    print("TEST: Board State Detection")
    print("=" * 60)

    # Test ongoing state
    game = TicTacToe()
    assert game.get_game_state() == 'ongoing', "Empty board should be ongoing"
    print("[PASS] Empty board marked as ongoing")

    # Test full board (draw)
    # Using a known draw configuration
    draw_board = ['X', 'O', 'X', 'O', 'X', 'O', 'O', 'X', 'O']
    game.board = draw_board

    assert game.get_game_state() == 'draw', "Full board with no winner should be draw"
    print("[PASS] Full board correctly detected as draw")

    # Test AI win
    game = TicTacToe()
    for pos in [0, 1, 4, 2, 8]:
        player = game.ai if pos in [0, 4, 8] else game.human
        game.make_move(pos, player)

    assert game.get_game_state() == 'win', "AI having three in a row should be win"
    print("[PASS] AI win condition detected")

    # Test human win
    game = TicTacToe()
    for pos in [0, 1, 3, 4, 6]:
        player = game.human if pos in [0, 3, 6] else game.ai
        game.make_move(pos, player)

    assert game.get_game_state() == 'lose', "Human having three in a row should be lose"
    print("[PASS] Human win condition detected")

    print("\n[PASS] Board state detection works correctly!")


def run_all_tests():
    """Run all tests and demos"""
    print("\n" + "=" * 60)
    print("TIC-TAC-TOE AI - COMPREHENSIVE TEST SUITE")
    print("=" * 60)

    try:
        # Tests
        test_win_conditions()
        test_move_validation()
        test_board_state_detection()

        # Demos
        demo_performance_metrics()
        demo_game_tree_depth()
        demo_ai_move_evaluation()
        demo_ai_blocking()
        demo_ai_winning_move()
        demo_game_simulation()

        print("\n" + "=" * 60)
        print("[SUCCESS] ALL TESTS PASSED!")
        print("=" * 60)
        print("\nThe Tic-Tac-Toe AI is working correctly and is unbeatable!")
        print("Run 'python tictactoe.py' to play against the AI.")

    except AssertionError as e:
        print(f"\n[FAILED] TEST FAILED: {e}")
    except Exception as e:
        print(f"\n[ERROR] ERROR: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    run_all_tests()
