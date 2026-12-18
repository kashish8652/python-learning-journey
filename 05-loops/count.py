# number=(input("Enter a number: "))
# # countstr = str(number)
# # print(countstr)
# count = len(number)
# print(len(number))

# # method 2

number = int(input("Enter a number: "))

number = abs(number)
count = 0

if number == 0:
    count = 1
else:
    while number > 0:
        count += 1
        number //= 10

print("Total digits:", count)