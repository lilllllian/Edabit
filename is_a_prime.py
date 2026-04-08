# range(x) starts at 0 - dividing by 0 will raise a ZeroDivisionError

import math

def prime(x):
    if x < 2: 
        return False
    # Start at 2 : avoid division by zero and skip the trivial dvisor 1
    # Stop at sqrt(x) : 
    for i in range(2, int(math.sqrt(x)) + 1):
        if x % i == 0:
            return False
    # Outside the loop
    return True

x = int(input())

print(prime(x))
