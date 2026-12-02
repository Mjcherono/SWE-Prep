# Each number is the height of a wall. Pick two walls that hold the most water.
# Water held = distance between the walls x the shorter wall's height.
def max_area(heights):
    # Start with the widest pair: one pointer at each end
    left, right = 0, len(heights) - 1
    best = 0

    while left < right:
        # Water between these two walls
        width = right - left
        best = max(best, width * min(heights[left], heights[right]))

        # Move the SHORTER wall inwards. Moving the taller one can't help:
        # the width shrinks and the shorter wall still limits the height.
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1

    return best


print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))   # 49  walls 8 and 7, distance 7
print(max_area([1, 1]))                        # 1
