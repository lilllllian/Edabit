'''
count.items():
returns each key-value pair in the dictionary as a tuple,
and the for loop unpacks each tuple into two variables simutaneously
'''

def majority_vote(lst):
    if not lst:
        return None
    
    # Count occurences of each element
    counts = {}
    for item in lst:
        counts[item] = counts.get(item, 0) + 1
        # .get(item, 0):
            # item: the key to look up
            # 0: the default value to return if the key don't exist yet
        
    majority = len(lst) / 2
    #element -> the key(e.g."A"), count -> the value(e.g.3)
    for element, count in counts.items(): 
        if count > majority:
            return element
        
    return None

raw = input("Enter elemrnts separated by spaces:")
lst = raw.split()

print("Majority vote :", majority_vote(lst))
