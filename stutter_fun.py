def stutter(word):
    w = word[:2]
    s = ""
    for i in range(2):
        # s += : appends each repetition instead of overwriting
        s += w + "... "
    # adds the full words at the end, outside the loop
    s += word + "?"
    return s

word = input()
print(stutter(word))