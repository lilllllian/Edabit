# zip(): 
# taking multiple lists and pairs them together 
# element by element into tuples

def interview(lst, tot):
    if len(lst) != 8:
        return "disqualified"
    if tot > 120:
        return "disqualified"
    limits = [5, 5, 10, 10, 15, 15, 20, 20]
    for item, limit in zip(lst, limits):
        if int(item) > limit:
            return "disqualified"
    '''
    for item in lst[:2]:
        if int(item) > 5:
            return "disqualified"
    for item in lst[2:4]:
        if int(item) > 10:
            return "disqualified"          
    for item in lst[4:6]:
        if int(item) > 15:
            return "disqualified"
    for item in lst[6:]:
        if int(item) > 20:
            return "disqualified"
    '''
    return "qualified"

lst = list(input().split(",")) # To split a list at every comma
tot = int(input())
print(interview(lst, tot))