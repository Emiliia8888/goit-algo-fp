import random
from collections import defaultdict

def simulate_dice_rolls(num_trials=1_000_000):
    counts = defaultdict(int)

    # Monte Carlo simulation
    for _ in range(num_trials):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        total = die1 + die2
        counts[total] += 1

    # Calculate probabilities
    probabilities = {
        total: (counts[total] / num_trials) * 100
        for total in range(2, 13)
    }

    return counts, probabilities

if __name__ == "__main__":
    # Run simulation
    trials = 1_000_000
    counts, probabilities = simulate_dice_rolls(trials)

    # Display results
    print(f"Number of trials: {trials}\n")
    print("Sum | Count      | Probability (%)")
    print("-------------------------------")
    for total in range(2, 13):
        print(f"{total:>3} | {counts[total]:>10} | {probabilities[total]:10.2f}")
