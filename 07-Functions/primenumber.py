number = int(input("Enter a number: "))
def is_prime(number):

    # if number <=1:
    #     return False
    
    # for i in range (2,number):
    #     if number % i == 0:
    #         return False
        
    # return True

    if number <= 1:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False

    return True
result = is_prime(number)
print(result)