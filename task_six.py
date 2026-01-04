import timeit


def greedy_algorithm(items, budget):
    # Calculate calorie-to-cost ratio and sort items
    sorted_items = sorted(
        items.items(),
        key=lambda x: x[1]["calories"] / x[1]["cost"],
        reverse=True
    )

    total_cost = 0
    total_calories = 0
    chosen_items = []

    for name, data in sorted_items:
        if total_cost + data["cost"] <= budget:
            total_cost += data["cost"]
            total_calories += data["calories"]
            chosen_items.append(name)

    return chosen_items, total_cost, total_calories

def dynamic_programming(items, budget):
    names = list(items.keys())
    costs = [items[name]["cost"] for name in names]
    calories = [items[name]["calories"] for name in names]

    n = len(items)

    # DP table
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    # Build table
    for i in range(1, n + 1):
        for w in range(budget + 1):
            if costs[i - 1] <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    dp[i - 1][w - costs[i - 1]] + calories[i - 1]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    # Recover selected items
    w = budget
    chosen_items = []

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen_items.append(names[i - 1])
            w -= costs[i - 1]

    chosen_items.reverse()

    total_cost = sum(items[item]["cost"] for item in chosen_items)
    total_calories = dp[n][budget]

    return chosen_items, total_cost, total_calories

def benchmark_groceries(items, budget, runs=1000):
    print(f"\nBudget: {budget}, Runs: {runs}")

    # Greedy benchmark
    greedy_timer = timeit.Timer(
        lambda: greedy_algorithm(items, budget)
    )
    greedy_time = greedy_timer.timeit(number=runs)

    # Dynamic Programming benchmark
    dp_timer = timeit.Timer(
        lambda: dynamic_programming(items, budget)
    )
    dp_time = dp_timer.timeit(number=runs)

    print(f"Greedy avg time: {(greedy_time / runs) * 1000:.6f} ms")
    print(f"DP avg time:     {(dp_time / runs) * 1000:.6f} ms")

    greedy_result = greedy_algorithm(items, budget)
    dp_result = dynamic_programming(items, budget)

    print("\nResults:")
    print(f"Greedy → Items: {sorted(greedy_result[0])}, Calories: {greedy_result[2]}")
    print(f"DP     → Items: {sorted(dp_result[0])}, Calories: {dp_result[2]}")

if __name__ == "__main__":
    Items = {
        "Pizza": {"cost": 50, "calories": 300},
        "Hamburger": {"cost": 40, "calories": 250},
        "Hot-dog": {"cost": 30, "calories": 200},
        "Pepsi": {"cost": 10, "calories": 100},
        "Cola": {"cost": 15, "calories": 220},
        "Potato": {"cost": 25, "calories": 350}
    }

    benchmark_groceries(Items, budget=100, runs=5000)
