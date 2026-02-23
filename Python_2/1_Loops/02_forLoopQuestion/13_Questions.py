# Count all letters,digits and  special symbols from a given string
'''Given: str1 = "P@#yn26at^&i5ve"
Expected Outcone:
Total counts of chars, digits, and symbols
chars = 8
Digits = 3
Symbol = 4'''


a = "sdfso@#yn26at^&i5ve"

char = 0
dig = 0
spchr = 0

for i in a:
    if i.isdigit():
        dig += 1
    elif i.isalpha():
        char += 1
    else:
        spchr +=1
print(f"your digits are {dig}\nYour alphabets are {char}\nYour special characters are {spchr}")
