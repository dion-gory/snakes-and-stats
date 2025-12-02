snakes = {
    99: 78,
    95: 75,
    92: 88,
    89: 68,
    62: 19,
    64: 60,
    48: 26,
    56: 53,
    16: 6,
}

# Ladders 🪜: start → end
ladders = {
    2: 38,
    7: 14,
    8: 31,
    15: 26,
    21: 42,
    28: 84,
    36: 44,
    51: 67,
    71: 91,
    78: 98,
    87: 94,
}

moves = {}
moves.update(ladders)
moves.update(snakes)