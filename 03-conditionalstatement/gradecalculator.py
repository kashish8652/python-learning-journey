maths = float(input("Enter your Maths marks: "))
science = float(input("Enter your Science marks: "))  
python = float(input("Enter your Python marks: "))
networking = float(input("Enter your Networking marks: "))
ds = float(input("Enter your Data Structures marks: "))

print("----RESULT----")

print("maths :", maths)
print("science :", science)
print("python :", python)
print("networking :", networking)
print("ds :", ds)

total_marks = maths + science + python + networking + ds
average = total_marks / 5
percentage = (total_marks / 500) * 100

marks = [maths, science, python, networking, ds]

if any(mark < 0 or mark > 100 for mark in marks):
        print("Invalid marks")

elif any(mark < 35 for mark in marks):
    print("You have failed in one or more subjects. Please work harder next time.")
   
else:
    print("total marks =", total_marks)
    print("average marks =", average)   
    print("percentage :",percentage,"%")

if percentage >= 90:
    print("Grade: A+")
   
elif percentage >= 80:
    print("Grade: A")

elif percentage >= 70:
    print("Grade: B")

elif percentage >= 60:
    print("Grade: C")

elif percentage >= 40:
    print("Grade: D")

else:
    print("Grade: F")
    