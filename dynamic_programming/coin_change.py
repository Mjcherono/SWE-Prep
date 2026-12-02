# Fewest coins needed to make amount (unlimited coins of each value), or -1 if impossible.
#
# Greedy ("always take the biggest coin") can fail: coins [1, 3, 4], amount 6
# greedy gives 4+1+1 = 3 coins, but 3+3 = 2 coins is better. So we try every coin.
#
#     fewest(a) = 1 + the smallest fewest(a - coin), over every coin that fits
def coin_change(coins, amount):
    # fewest[a] = fewest coins to make a. Start with "impossible" (infinity).
    fewest = [float("inf")] * (amount + 1)
    fewest[0] = 0   # making 0 needs no coins

    # Work out every amount from 1 upwards, using answers already found below it
    for a in range(1, amount + 1):
        for coin in coins:
            # Use this coin last: one coin + the best way to make the rest
            if coin <= a:
                fewest[a] = min(fewest[a], fewest[a - coin] + 1)

    # Still infinity means it can't be made
    return fewest[amount] if fewest[amount] != float("inf") else -1


print(coin_change([1, 2, 5], 11))   # 3   (5 + 5 + 1)
print(coin_change([1, 3, 4], 6))    # 2   (3 + 3), greedy would say 3
print(coin_change([2], 3))          # -1
print(coin_change([1], 0))          # 0
