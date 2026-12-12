subject1 = input("enter your subject1:")
marks1 = int(input("enter your subject1 marks:"))

subject2 = input("enter your subject2:")
marks2 = int(input("enter your subject2 marks:"))

subject3 = input("enter your subject3:")
marks3 = int(input("enter your subject3 marks:"))

subject4 = input("enter your subject4:")
marks4 = int(input("enter your subject4 marks:"))

subject5 = input("enter your subject5:")
marks5 = int(input("enter your subject5 marks:"))

total = marks1 + marks2 + marks3 + marks4 + marks5

average = total / 5

percentage = (total / 500) * 100

print("total marks=", total)
print("average marks=", average)
print("percentage=", percentage, "%")