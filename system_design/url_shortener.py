# URL shortener, the part you might be asked to code:
# give each link a unique number, and turn that number into a short code.

ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"   # 62 characters


# Number -> short code (like writing the number in base 62 instead of base 10)
def encode(n):
    if n == 0:
        return ALPHABET[0]
    code = ""
    while n > 0:
        n, digit = divmod(n, 62)
        code = ALPHABET[digit] + code   # add each digit to the front
    return code


# Short code -> number (the reverse)
def decode(code):
    n = 0
    for ch in code:
        n = n * 62 + ALPHABET.index(ch)
    return n


# The "database": short code -> long URL
links = {}

# The next unused number. (In a real system, each server gets its own block of
# numbers from a central counter, so two servers never use the same one.)
next_number = 10_000_000_000


# Save a long URL and return its short link
def shorten(long_url):
    global next_number
    code = encode(next_number)
    next_number += 1
    links[code] = long_url
    return "https://sho.rt/" + code


# Find the long URL for a code (None means "not found")
def resolve(code):
    return links.get(code)


# Tests
print(encode(125), decode("21"))         # 21 125
print(len(encode(62 ** 7 - 1)))          # 7  (7 characters = 3.5 trillion links)
short = shorten("https://example.com/a/very/long/path")
print(short)                             # https://sho.rt/aUKYOA
print(resolve(short[-6:]))               # https://example.com/a/very/long/path
