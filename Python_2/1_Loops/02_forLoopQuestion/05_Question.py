# Sum up to n terms.

n = int(input("Enter the number for sum up to n terms:"))
sum = 0
for i in range(1,n+1):
    sum = sum + i
    print("Sum of n terms is:", sum)