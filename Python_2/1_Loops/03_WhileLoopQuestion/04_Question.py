# Accept a number and check if it is a palindromic number (If number and its reverse are equal)

a = int(input("Tell your number:"))

copy = a
rev = 0

while a > 0:
    rev = rev * 10 + a % 10
    a = a // 10


if copy == rev:
    print("Palindromic number")
else:
    print("Not a palindromic number")