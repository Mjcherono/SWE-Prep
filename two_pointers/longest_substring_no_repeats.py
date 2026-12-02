# Length of the longest stretch of s with no repeated characters (sliding window)
def longest_unique(s):
    # Where each character was last seen
    last_seen = {}

    # The window is s[start .. i]; it never contains a repeat
    start = 0
    best = 0

    for i, ch in enumerate(s):
        # ch is already inside the window: move the start just past its last position
        if ch in last_seen and last_seen[ch] >= start:
            start = last_seen[ch] + 1

        # Record this character and measure the window
        last_seen[ch] = i
        best = max(best, i - start + 1)

    return best


print(longest_unique("abcabcbb"))   # 3  "abc"
print(longest_unique("bbbbb"))      # 1  "b"
print(longest_unique("pwwkew"))     # 3  "wke"
print(longest_unique(""))           # 0
