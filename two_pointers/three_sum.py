# All the different groups of 3 numbers that add up to 0 (no repeated groups)
def three_sum(nums):
    # Sorting lets two pointers move towards the right total, and puts repeats side by side
    nums = sorted(nums)
    result = []

    # Fix the first number, then find two more that cancel it out
    for i in range(len(nums) - 2):
        # Skip a first number we've already tried
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        left, right = i + 1, len(nums) - 1

        while left < right:
            total = nums[i] + nums[left] + nums[right]

            # Too small: move left up to a bigger number
            if total < 0:
                left += 1
            # Too big: move right down to a smaller number
            elif total > 0:
                right -= 1
            # Found one: record it, then skip repeats on both sides
            else:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1

    return result


print(three_sum([-1, 0, 1, 2, -1, -4]))   # [[-1, -1, 2], [-1, 0, 1]]
print(three_sum([0, 0, 0, 0]))            # [[0, 0, 0]]
print(three_sum([1, 2, 3]))               # []
