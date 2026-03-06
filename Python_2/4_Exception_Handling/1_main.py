
# a = int(input("Tell your number:-"))
    
# try:
#     print(10/a)
# except Exception as err:
#     print(f"Sorry there is an err as {err}")

# else:
#     print("Good there is no exception")

# finally:
#     print("I will run no matter what")

# print("Ok i have done the division")

age = int(input("tell your age :-"))

if age < 10 or age > 18:
    raise ValueError("Your age must be between 10 and 18")
else:
    print("Welcome to the club")

print("the club will start soon")