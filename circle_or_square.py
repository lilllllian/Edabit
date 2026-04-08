import math

def circle_or_square(rad, area):
    circumference = rad * 2 * math.pi
    perimeter = math.sqrt(area) * 4
    return  circumference >= perimeter 
    
rad = int(input())
area = int(input())
print(circle_or_square(rad, area))