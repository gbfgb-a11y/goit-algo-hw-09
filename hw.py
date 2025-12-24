import timeit

COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount):
    """
    Жадібний алгоритм видачі решти.
    """
    result = {}
    remaining = amount

    for coin in COINS:
        count = remaining // coin
        if count > 0:
            result[coin] = count
            remaining -= coin * count

    return result


def find_min_coins(amount):
    """
    Алгоритм динамічного програмування для мінімізації кількості монет.
    """
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    prev_coin = [0] * (amount + 1)

    for coin in COINS:
        for i in range(coin, amount + 1):
            if dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                prev_coin[i] = coin

    result = {}
    current = amount

    while current > 0:
        coin = prev_coin[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin

    return result


if __name__ == "__main__":
    amount = 113

    print("Жадібний алгоритм:")
    print(find_coins_greedy(amount))

    print("\nДинамічне програмування:")
    print(find_min_coins(amount))

    # Порівняння швидкодії
    greedy_time = timeit.timeit(
        lambda: find_coins_greedy(10000), number=1000
    )

    dp_time = timeit.timeit(
        lambda: find_min_coins(10000), number=100
    )

    print("\nЧас виконання:")
    print(f"Greedy: {greedy_time:.6f} сек")
    print(f"DP: {dp_time:.6f} сек")
