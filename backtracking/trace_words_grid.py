def find_traceable_words(board, words):
    # Build a trie (prefix tree) from nested dicts.
    # Each key is a letter; "$" marks that a word ends here and stores it.
    trie = {}
    for word in set(words):              # set() drops duplicates
        node = trie
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = word

    rows, cols = len(board), len(board[0])
    found = []

    # Walk from cell (r, c), following the trie one letter at a time
    def dfs(r, c, parent):
        ch = board[r][c]
        node = parent[ch]

        # A word ends here: record it, and remove it so it isn't found twice
        if "$" in node:
            found.append(node.pop("$"))

        # Mark this cell as used, so the path can't come back to it
        board[r][c] = "#"

        # Try the 4 neighbours (no diagonals), but only if the trie has that next letter
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in node:
                dfs(nr, nc, node)

        # Undo the mark so other paths can use this cell (backtracking)
        board[r][c] = ch

        # Nothing left to find down this branch: cut it off so we never walk it again
        if not node:
            del parent[ch]

    # Start a walk from every cell whose letter begins some word
    for r in range(rows):
        for c in range(cols):
            if board[r][c] in trie:
                dfs(r, c, trie)

    return sorted(found)


board = [["c", "a", "t"],
         ["o", "r", "s"],
         ["d", "o", "g"]]
print(find_traceable_words(board, ["rats"]))                                       # ['rats']
print(find_traceable_words(board, ["dog", "cart", "star", "tat", "cod", "dog"]))   # ['cod', 'dog', 'star']
print(find_traceable_words([["a"]], ["aa", "a"]))                                  # ['a']
