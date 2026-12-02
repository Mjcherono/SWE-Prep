# Length of the longest sequence of letters found in both strings, in order
# (not necessarily next to each other): "abcde" and "ace" -> "ace" = 3
#
# Compare the strings letter by letter, filling in a table:
#   table[i][j] = answer for the first i letters of a and the first j letters of b
def lcs(a, b):
    # One extra row and column of zeros: an empty string shares nothing
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]

    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            # Same letter: it's part of the answer, so 1 + the answer without both letters
            if a[i - 1] == b[j - 1]:
                table[i][j] = table[i - 1][j - 1] + 1
            # Different: drop a letter from one string or the other, keep the better
            else:
                table[i][j] = max(table[i - 1][j], table[i][j - 1])

    # Bottom-right corner = answer for the whole of both strings
    return table[len(a)][len(b)]


print(lcs("abcde", "ace"))   # 3  "ace"
print(lcs("abc", "abc"))     # 3
print(lcs("abc", "def"))     # 0
