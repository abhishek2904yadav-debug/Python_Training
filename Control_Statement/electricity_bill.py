#Q.2--- You need to calculate the total bill based on the the no f units.

# * 0 - 100 units : 1.5 rs per unit
# *101- 200 units: 3.5 Rs per unit
# remaining units: 5 rs per unit 
# you need to add Rs 50 as a fixed charged
# if the bill exceed Rs 2000 then add a surplus charge of 10% on the total bill.

no_of_units = float(input("Enter the no of units: "))
Bill = 0
fixed_charge = 50

if no_of_units <= 100:
    Bill  = fixed_charge + no_of_units * 1.5
elif no_of_units <= 200:
    Bill = fixed_charge + 100*1.5 + (no_of_units - 100) * 3.5
else:
    Bill = fixed_charge + 100*1.5 + 100*3.5 + (no_of_units - 200) * 5

if Bill > 2000:
    Bill += Bill * 0.1

print("Total Bill: ", Bill)