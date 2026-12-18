number = int(input("enter a number:"))
def factorial(number):
    result = 1
    for i in range (1,number+ 1):
        result = result*i
    return result
answer =factorial(number)
print(answer)