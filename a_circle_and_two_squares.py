def square_areas_difference(x):
    big_rec = (x*2)**2
    small_rec = big_rec / 2
    return big_rec - small_rec

while True:
    try:
        x = int(input())
        if x == 0:
            break
        print(int(square_areas_difference((x))))
    except EOFError:
        break