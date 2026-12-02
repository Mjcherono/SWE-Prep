# Return the positions of the two numbers that add up to target
def sum_two(nums, target):
    # Hash map of numbers already seen: number -> its position
    num_index = {}

    # enumerate gives the position (i) and the number together
    for i, num in enumerate(nums):
        # The partner this number needs to reach the target
        complement = target - num

        # Seen the partner already? Then we have our pair
        if complement in num_index:
            return [num_index[complement], i]

        # Otherwise remember this number for later
        num_index[num] = i


print(sum_two([2, 7, 11, 15], 9))   # [0, 1]  because 2 + 7 = 9
print(sum_two([3, 2, 4], 6))        # [1, 2]  because 2 + 4 = 6
print(sum_two([3, 3], 6))           # [0, 1]  was [0, 0] before the fix
