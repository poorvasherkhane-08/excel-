actualpin=1011
balance=500


enterpin=int(input("enter a pin"))
withdrawl=int(input("enter withdral amount"))

if actualpin == enterpin and balance>=withdrawl:
    print("transaction successful")

else:
    print("transaction failed")
