a =float(input("enter your first number:"))
b = float(input("enter your second number:"))

print("---select your operations:"'+','-','*','/'" ----")
op = input("enter operator:")

if op == "+":
    print(a+b)
elif op =="-":
    print(a-b)
elif op == "*":
    print(a*b)
elif op == "/":
    print(a/b)

else:
    print("INVALID CHOICE")