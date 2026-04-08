def add(n1, n2):
    if n1 == "" or n2 == "" or n1 is None or n2 is None:
        return "Invalid Operation"
    return str(int(n1) + int(n2))
    
try:
    n1 = input()
    n2 = input()
    print(add(n1, n2))
except EOFError:
    print("Invalid Operation")
