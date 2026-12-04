user_name = input("Enter Your Name: ")
units = int(input("How many units did you use? "))
demand_charge = 50
# claculation
if units>0 and units<=75:
    payment = units * 5
elif units >= 76 and units <= 200:
    payment = (75 * 5) + ((units - 75) * 7)
elif units >= 201 and units <= 300:
    payment = (75 * 5) + (125 * 7) + ((units - 200) * 8)
elif units >= 300:
    payment = (75 * 5) + (125 * 7) + (100 * 8) + ((units - 300) * 10)
else:
    payment = 0

if units >= 0: 
    sub_payment = (payment + demand_charge)
    total_payment = sub_payment + (sub_payment * 0.05)
    print(f"Hello {user_name}, your total payment is : BDT {total_payment:.2f}")
else:
    print(f"Hello {user_name}, your total payment is : BDT {payment:.2f}")