from main import moves


def solve_position_recursive(position, memo):
    """
    Recursively calculate expected rolls for a single position based on current estimates.

    Args:
        position: Current position on the board
        memo: Dictionary with current estimates for all positions

    Returns:
        Updated expected value for this position
    """
    # Base case: already at or past position 100
    if position >= 100:
        return 0

    # Calculate expected rolls from this position
    expected = 0

    for dice_value in range(1, 7):
        new_position = position + dice_value

        # Apply snake or ladder if present
        if new_position in moves:
            new_position = moves[new_position]

        # Use current estimate from memo (or 0 if not yet computed)
        # This is the key: we use the current estimate, which gets refined over iterations
        expected += 1 + memo.get(new_position, 0)

    # Average over all 6 dice outcomes
    return expected / 6


def refine_all_positions(memo):
    """
    Recursively refine estimates for all positions by calling solve_position_recursive
    for each position from 99 down to 0.

    Args:
        memo: Dictionary with current estimates

    Returns:
        Updated memo dictionary
    """
    new_memo = {}

    # Process positions from 99 down to 0
    for position in range(99, -1, -1):
        new_memo[position] = solve_position_recursive(position, memo)

    return new_memo


def solve_snakes_and_ladders(max_iterations=1000, epsilon=1e-9):
    """
    Solve the puzzle using recursive value iteration.

    Recursively refines estimates until convergence.

    Args:
        max_iterations: Maximum number of refinement iterations
        epsilon: Convergence threshold

    Returns:
        Expected number of rolls to complete the game from position 0
    """
    memo = {}

    # Recursively refine until convergence
    def iterate(iteration, memo):
        if iteration >= max_iterations:
            return memo

        # Recursively compute new estimates for all positions
        new_memo = refine_all_positions(memo)

        # Check for convergence
        if memo:
            max_change = max(abs(new_memo.get(pos, 0) - memo.get(pos, 0))
                           for pos in range(100))

            if max_change < epsilon:
                print(f"Converged after {iteration + 1} iterations")
                return new_memo

        # Recursive call for next iteration
        return iterate(iteration + 1, new_memo)

    final_memo = iterate(0, memo)
    return final_memo[0]


if __name__ == "__main__":
    result = solve_snakes_and_ladders()
    print(f"Expected number of rolls to complete the game: {result:.4f}")
