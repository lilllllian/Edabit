def solve_for_exp(a, b):
    count = 1
    while b != a:
        b = int(b / a)
        count += 1
    return count

a = int(input())
b = int(input())

print(solve_for_exp(a, b))
    