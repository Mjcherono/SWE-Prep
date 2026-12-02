# Simpler: treat the number as text and swap the characters
def convert_five_simple(n):
    return int(str(n).replace("0", "5"))



# Replace every 0 digit in n with 5, e.g. 1004 -> 1554
def convert_five(n):
    mul = 1    # place value of the current digit: 1, 10, 100...
    ans = 0

    while n > 0:
        # Take the last digit off n
        last = n % 10
        n //= 10

        # Swap a 0 for a 5, then put the digit back in its place
        if last == 0:
            last = 5
        ans = mul * last + ans

        mul *= 10   # next digit is one place further left

    return ans


for n in [1004, 121, 1000, 5]:
    print(n, convert_five(n), convert_five_simple(n))
# 1004 1554 1554
# 121  121  121
# 1000 1555 1555
# 5    5    5
