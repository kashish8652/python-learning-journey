amount = float(input("enter purchase amount: "))
membership_type = input("enter membership type (premium/regular): ")

print("original amount:", amount)

if (membership_type == "premium"):
    discount = 20
    print("discount applied:", str(discount) + "%")
    discounted_amount = amount * discount / 100
    print("discounted amount:", discounted_amount)
    final_amount = amount - discounted_amount
    print("final amount:", final_amount)

else:
    discount = 10
    print("discount applied:", str(discount) + "%")
    discounted_amount = amount * discount / 100
    print("discounted amount:", discounted_amount)
    final_amount = amount - discounted_amount
    print("final amount:", final_amount)