n=int(input("enter number of tickets:"))
p=float(input("enter price"))
c=int(input("enter category 1 or 0:"))
amount=p*n
discount=0
if n>15:
    discount+=20
if c==1:
    discount+=5
if discount>0:
    amount=amount-(amount*discount/100)
    if n>15 and c==1:
        print("discount applied- 1.MaxTicket 2.Student")
    elif n>15:
        print("Max discount applied")
    else:
        print("Student Discount Applied")
else:
    print("No Discount")
print("Total amount:",amount)
