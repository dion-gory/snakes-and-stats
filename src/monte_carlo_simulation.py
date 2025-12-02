import random

from main import moves


def roll_dice():
    return random.randint(1, 6)


def play_game():
    position = 0
    rolls = 0
    while True:
        if position >= 100:
            break
        dice_value = roll_dice()
        rolls += 1
        position += dice_value
        if position in moves:
            position = moves[position]
    # print("Number of rolls to reach or exceed position 100:", rolls)
    return rolls


def monte_carlo_simulation(num_simulations):
    results = []
    for _sim in range(num_simulations):
        rolls = play_game()
        results.append(rolls)
        print(f"Simulation {_sim + 1}: Number of rolls = {rolls}")
    avg_num_rolls = sum(results) / num_simulations
    print(f"Average number of rolls over {num_simulations} simulations: {avg_num_rolls}")


if __name__ == "__main__":
    monte_carlo_simulation(10000)