import bisect

def running_median(nums):
    sorted_nums = []
    medians = []
    for num in nums:
        bisect.insort(sorted_nums, num)   
        # insert in the right place, keeping it sorted
        mid = len(sorted_nums) // 2
        if len(sorted_nums) % 2 == 1:
            medians.append(sorted_nums[mid])
        else:
            medians.append((sorted_nums[mid - 1] + sorted_nums[mid]) / 2)
    return medians

print(running_median([5, 15, 1, 3]))   # [5, 10.0, 5, 4.0]

