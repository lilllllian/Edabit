def snakefill(n):
    area = n * n
    length = 1
    e = 0
    while length < area:
        length *= 2 
        e += 1
    return e - 1

n = int(input())
print(snakefill(n)) 