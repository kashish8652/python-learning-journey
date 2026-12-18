marks = float(input("enter your marks:"))

def calculate_grade(marks):
   if marks < 0 or  marks > 100:
     return "Invalid input"
   else:
        if marks >= 90:
            return ("grade A")
        elif marks >= 80:
            return ("grade B")
        elif marks >= 70:
             return ("grade C")
        elif  marks >= 50:
         return ("grade D")

        else:
         print("fail")

result = calculate_grade(marks)
print(result)