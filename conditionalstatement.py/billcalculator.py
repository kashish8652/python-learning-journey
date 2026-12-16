unit_consumed = int(input("Enter the number of units consumed: "))
if unit_consumed <= 0:
    print("Invalid input. Please enter a positive number of units.")

else:
    if unit_consumed <= 100:
       bill_amount = unit_consumed * 3
       print("final amount:", bill_amount)

    elif unit_consumed <= 200:
      bill_amount  = unit_consumed * 3 + (unit_consumed - 100) * 5
      print("final amount:", bill_amount)
    elif unit_consumed <= 300:
      bill_amount = unit_consumed * 3 + (unit_consumed - 100) * 5 + (unit_consumed - 200) * 7
      print("final amount:", bill_amount)

    else:
        bill_amount = unit_consumed * 3 + (unit_consumed - 100) * 5 + (unit_consumed - 200) * 7 + (unit_consumed - 300) * 10
        print("final amount:", bill_amount)
        
    if bill_amount > 2000:
     surcharge = (bill_amount * 5)/100
     bill_amount += surcharge
     final_amount = bill_amount
     print("Surcharge applied: 5%")






