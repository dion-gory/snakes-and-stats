import numpy as np
from main import moves


def build_transition_matrix():
    """
    Build the transition matrix for the Snakes and Ladders Markov chain.

    State 0-99 are transient states, state 100 is an absorbing state.
    P[i][j] = probability of transitioning from state i to state j in one roll.

    Returns:
        101x101 numpy array representing the transition matrix
    """
    # Initialize 101x101 matrix (states 0-100)
    P = np.zeros((101, 101))

    # State 100 is absorbing
    P[100][100] = 1.0

    # Fill in transitions for states 0-99
    for position in range(100):
        # For each dice value (1-6)
        for dice_value in range(1, 7):
            new_position = position + dice_value

            # Apply snake or ladder if present
            if new_position in moves:
                new_position = moves[new_position]

            # Cap at position 100 (absorbing state)
            if new_position >= 100:
                new_position = 100

            # Each dice outcome has probability 1/6
            P[position][new_position] += 1.0 / 6.0

    return P


def solve_expected_steps():
    """
    Solve for expected number of steps to reach the absorbing state (position 100)
    from each starting position using the fundamental matrix approach.

    For an absorbing Markov chain, we can partition the transition matrix as:
    P = [Q  R]
        [0  I]

    where Q = transitions between transient states (0-99)
          R = transitions from transient to absorbing states
          I = identity for absorbing states

    The fundamental matrix N = (I - Q)^(-1) gives expected visits to each transient state.
    The expected number of steps from state i is the sum of row i in N.

    Returns:
        Expected number of rolls to reach position 100 from position 0
    """
    P = build_transition_matrix()

    # Extract Q (transient to transient transitions)
    # States 0-99 are transient, state 100 is absorbing
    Q = P[0:100, 0:100]

    # Create identity matrix for transient states
    I = np.eye(100)

    # Compute fundamental matrix N = (I - Q)^(-1)
    N = np.linalg.inv(I - Q)

    # Expected number of steps from state i is the sum of row i in N
    # (this counts expected visits to all transient states before absorption)
    expected_steps = np.sum(N, axis=1)

    # Return expected steps from position 0
    return expected_steps[0]


def solve_using_linear_system():
    """
    Alternative method: Solve for expected steps using a system of linear equations.

    Let E[i] = expected number of steps from position i to reach position 100.

    For i < 100:
        E[i] = 1 + sum over all dice outcomes (probability * E[new_position])

    For i = 100:
        E[100] = 0

    This gives us a system of linear equations we can solve directly.

    Returns:
        Expected number of rolls to reach position 100 from position 0
    """
    # Create coefficient matrix A and constant vector b
    # We solve: A * E = b, where E is the vector of expected steps
    A = np.zeros((101, 101))
    b = np.zeros(101)

    # Equation for absorbing state: E[100] = 0
    A[100][100] = 1.0
    b[100] = 0.0

    # Equations for transient states (0-99)
    for position in range(100):
        # E[position] = 1 + (1/6) * sum(E[new_positions])
        # Rearranging: E[position] - (1/6) * sum(E[new_positions]) = 1
        A[position][position] = 1.0

        for dice_value in range(1, 7):
            new_position = position + dice_value

            # Apply snake or ladder if present
            if new_position in moves:
                new_position = moves[new_position]

            # Cap at position 100
            if new_position >= 100:
                new_position = 100

            A[position][new_position] -= 1.0 / 6.0

        b[position] = 1.0

    # Solve the system
    E = np.linalg.solve(A, b)

    return E[0]


if __name__ == "__main__":
    print("Solving using fundamental matrix approach:")
    result1 = solve_expected_steps()
    print(f"Expected number of rolls: {result1:.4f}\n")

    print("Solving using linear system approach:")
    result2 = solve_using_linear_system()
    print(f"Expected number of rolls: {result2:.4f}")
