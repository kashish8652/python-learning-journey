basic_salary = float(input("Enter your basic salary: "))

if basic_salary <= 0:
    print("Invalid salary input. Please enter a valid salary amount.")
else:
    if basic_salary < 20000:
        hra_rate = 20
        da_rate = 80
    elif basic_salary <= 50000:
        hra_rate = 25
        da_rate = 90
    else:
        hra_rate = 30
        da_rate = 95

    hra = basic_salary * hra_rate / 100
    da = basic_salary * da_rate / 100
    gross_salary = basic_salary + hra + da

    print("---SALARY SLIP---")
    print("basic salary:", basic_salary)
    print("HRA rate:", hra_rate, "%")
    print("HRA amount:", hra)
    print("DA rate:", da_rate, "%")
    print("DA amount:", da)
    print("gross salary:", gross_salary)