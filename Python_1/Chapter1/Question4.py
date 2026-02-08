# Python code to reverse a string

# # Using slicing method
# string = input("Enter string : ")
# print(string[-1::-1])


# Using for loop 
a = input("Enter String :")
for i in range(len(a)-1,-1,-1):
    print(a[i],end="")