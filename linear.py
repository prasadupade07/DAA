# PRACTICAL 1: LINEAR ALGORITHMS
numbers = [12, 45, 7, 23, 89, 34, 56]
print("List:", numbers)

#------------1. Linear Search ----------
# Goal: find where the number is in the list
def linear_search(items,target):
    for i in range(len(items)):      #Visit every position
        if items[i] == target:       #is this the number we want?
            return i                 #yes! give back its position
    return -1                        #wnt through all, not found

target = 23
pos = linear_search(numbers, target)
if pos != -1:
    print(f"{target} found at position {pos}")
else:
    print(f"{target} not found")
#------------2. Find the Largest Number ------------
def find_largest(items):
    largest = items[0]              #assume first is the biggest
    for value in items:
        if value > largest:         #found a bigger one
            largest= value
    return largest 

print("Largest number:", find_largest(numbers))

#------------3. Sum of all numbers------------
def find_sum(items):
    total = 0
    for value in items:
        total = total + value       # keep adding
    return total

print("Sum of numbers:", find_sum(numbers))

