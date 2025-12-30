import time

coins = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount):
    result = {}
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count
    return result


def find_min_coins(amount):
    min_coins = [float('inf')] * (amount + 1)
    min_coins[0] = 0
    coin_used = [0] * (amount + 1)
    
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and min_coins[i - coin] + 1 < min_coins[i]:
                min_coins[i] = min_coins[i - coin] + 1
                coin_used[i] = coin
    
    result = {}
    current = amount
    while current > 0:
        coin = coin_used[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin
    
    return result


if __name__ == "__main__":
    test_amounts = [113, 1000, 5000]
    
    print("Порівняння алгоритмів:")
    print("-" * 60)
    
    for amount in test_amounts:
        print(f"\nСума: {amount}")
        
        start = time.time()
        greedy_result = find_coins_greedy(amount)
        greedy_time = time.time() - start
        print(f"Жадібний алгоритм: {greedy_result}")
        print(f"Час виконання: {greedy_time:.6f} сек")
        
        start = time.time()
        dp_result = find_min_coins(amount)
        dp_time = time.time() - start
        print(f"Динамічне програмування: {dp_result}")
        print(f"Час виконання: {dp_time:.6f} сек")
