#For loop

# for i in range(1,21,1):
#     print(i)

# for i in range(16,0,-1):
#     print(i)

# for i in range(-5,-16,-1):
#     print(i)


# for i in range(7,71,7):
#     print(i)

# n = int(input("Which table you want: "))

# for i in range(n, (n*10)+1,n):
#     print(i)


# a = "SHERYIANS TEACHES INDUSTRY THINGS"
# print(len(a))

# a = "SHERYIANS IS COOL"

# for i in a:
#     print(i)

# for i in range(1,21):
#     if i == 15:
#         break
#     else:
#         print(i)

# for i in range(1,21):
#     if i == 15:
#         continue
#     else:
#         print(i)

for i in range(1,21):
    if i == 15:
        print("break statement is executed")
        break
    print(i)

else:
    print("Break statement is not executed")