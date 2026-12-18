number =int(input("enter a number:"))
count = 1
while (count == number):
    if (number % 1 ) or (number % number) :
        print(number, "is a prime number")
    else:
        print(number, "is not a prime number")