customer_name=input("enter customer name")
customer_unit=float(input("enter customer unit"))

if customer_unit<100:
    price=customer_unit*5
    print("you have to pay $"+str(price))
elif customer_unit > 100 or customer_unit < 200:
    price=customer_unit*7
    print("you have to pay $"+str(price))
else:
    price=customer_unit*10
    print("you have to pay $" + str(price))