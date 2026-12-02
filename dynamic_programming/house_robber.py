# Houses in a row, each with some money. You can't take from two houses next to each other.
# What's the most you can take?
#
# At each house there are two choices:
#   - skip it:  keep the best total up to the previous house
#   - take it:  its money + the best total up to two houses back
#     best(i) = max(best(i-1), money[i] + best(i-2))
def rob(money):
    # best_two_back = best total up to two houses ago, best_one_back = up to the last house
    best_two_back, best_one_back = 0, 0

    for m in money:
        # Best of skipping this house or taking it
        best_here = max(best_one_back, m + best_two_back)

        # Move along one house
        best_two_back, best_one_back = best_one_back, best_here

    return best_one_back


print(rob([1, 2, 3, 1]))      # 4   houses 1 and 3: 1 + 3
print(rob([2, 7, 9, 3, 1]))   # 12  houses 1, 3, 5: 2 + 9 + 1
print(rob([]))                # 0
