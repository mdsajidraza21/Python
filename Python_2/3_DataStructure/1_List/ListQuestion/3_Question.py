# Find the greatest element and print its index too.

l = [12,435,67,89,23,25,69]

largest = l[0]
index = 0

for i in range(len(l)):
    if l[i] > largest:
        largest = l[i]
        index = i

print(f"Your largest number is {largest} at index {index}")