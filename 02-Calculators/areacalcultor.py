object = ("choose your object:",'rectangle','square','circle')
selected = input("enter your selected object:")

# rectangle
if selected == "rectangle":
    a = float(input("enter length:"))
    b = float(input("enter breadth:"))
    print("area of rectangle:",a*b)

# square
elif selected == "square":
    a = float(input("enter side:"))
    print("area of square:",a*a)

# circle
elif selected == "circle":
    r = float(input("enter radius:"))
    print("area of circle:",3.14*r*r)

else:
    print("INVALID CHOICE")
    