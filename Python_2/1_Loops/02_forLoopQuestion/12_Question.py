# Check string is palindrome or not


a = "SHERYIANS"

b = ""
for i in range(len(a)-1,-1,-1):
    b = b + a[i]
if b == a:
    print("your string is pallindrome")
else:
    print("Its not a pallindrome")
