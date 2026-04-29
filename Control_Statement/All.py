#q.1--- You Own a parking Lot and you have a different pricing for different no of 





"""no_of_hours = float(input("Hours spend : "))
Bill = 0

if no_of_hours <= 2:
    Bill = no_of_hours * 100
elif no_of_hours <= 5:
    Bill = 2*100 + (no_of_hours - 2)*50
else:
    Bill = 2*100 + 3*50 + (no_of_hours - 5) *25
print("Total Bill: ", Bill)
"""


#Q.2--- You need to calculate the total bill based on the the no f units.

# * 0 - 100 units : 1.5 rs per unit
# *101- 200 units: 3.5 Rs per unit
# remaining units: 5 rs per unit 
# you need to add Rs 50 as a fixed charged
# if the bill exceed Rs 2000 then add a surplus charge of 10% on the total bill.

"""no_of_units = float(input("Enter the no of units: "))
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
"""


# Q.3 :-- A smart traffic system tracks overspeeding vehicles. If speed > 80 → fine ₹500. If >100 → ₹1000. 
# If repeated violation → double fine. 

"""speed = int(input("Enter the speed of the vehicle: "))
Repeated = input("Is it a repeated violation? (yes/no): ")
fine = 0

if  speed > 100:
    if Repeated == "yes":
        fine = 1000*2
    else:
        fine = 1000
elif speed > 80:
    if Repeated == "yes":
        fine = 500*2
    else:
        fine = 500
print("Fine: ", fine)"""


# q.4 :-- User gets max 3 attempts. If correct → "Login Successful". If 3 wrong → "Account Locked". ::: Tag: Wipro 2023 

# for i in range(4):
#     if password == "admin123":
#         print("Login Successful")
#         break
#     else:
#         if i < 3:
#             print("Wrong password. Try again.")
#             password = input("Enter the password: ")
#         else:
#             print("Account Locked")


#  sir version
"""
flag = 0
for i in range(3):
    password = input("Enter the password: ")
    if password == "123":
        print("Login Successful")
        flag = 1
        break
    
    else:
        print("Wrong Password!!!!")
if not flag:
        print("Account Locked") 
"""
        
        
# Q.5 :--If amount ≥5000 → 20% discount 
# If ≥3000 → 10% 
# Else → no discount 
# If user is premium → extra 5%  :::: Tag: Capgemini 2022  
        
         
"""
amt  = int(input("Enter the amount: "))
premium = input(" premium membership? (yes/no): ")

if amt >= 5000:
    amt = amt *0.8
elif amt >= 3000:
    amt = amt * 0.9

if premium == "yes":
    amt = amt * 0.95

print("Final Amount: ", amt)

"""
#Q.6:--Game checks numbers till 0 is entered. Count odd & even numbers. ::Tag: Cognizant 2023  

"""num = int(input("enter a no."))
even,odd = 0,0
while(num):
    if num % 2 == 0:
        even += 1
    else:
        odd += 1
        
    num = int(input("Enter no. :"))
print("Even Count :", even)        
print("Odd Count :", odd) 
"""
# Q.7:--Withdraw only if: 
# • Balance ≥ amount  
# • Minimum balance ₹1000 maintained 
# Else show reason  ::Tag: Accenture 2024 
"""
balance = float(input("Balance: "))
withdraw = float(input("Enter the amount to withdraw: "))

if withdraw  > (balance - 1000):
    print("Transaction failed due to insufficient funds and minimum balance mantained .")
else :
    balance -= withdraw
    print("Transaction successful. Remaining balance: ", balance)
"""


# Q.8 ---Password must have: 
# • ≥8 chars  
# • 1 digit  
# • 1 uppercase  
# • 1 special char 
# Else show missing criteria  :::Tag: Tech Mahindra 2024
"""
password = input("Enter a password :")
#Ashu@1234
hasUpper = False
hasDigit = False
hasSymbol = False
hasLen = len(password)>= 8
for i in password:
    if i.isupper():
        hasUpper = True
    elif i.isdigit():
        hasDigit = True
    elif i.islower():
        hasLower = True
    else:
        hasSymbol = True

if hasSymbol and hasDigit and hasUpper and hasLen :
    print("Strong")
else:
    print("Weak")

"""
# Q.9:-- Seats available → confirm 
# Else → waitlist 
# If VIP → override 
"""
avail = 0 
Seats = int(input("Seats Required :"))
Vip = input("Enter Vip Status?(yes/no) : ")

if Vip == "yes" or Seats <= avail:
    print("ticket Confirmed")
else:
    print("Waiting...")
"""



# Price increases: 
# • Demand High → +20%  
# • Weekend → +10%  
# • Both → cumulative 


base = int(input("Enter the Base Price:"))
demand = input("Is Demand(high/low): ")
weekend = input("Is it a weekend? (yes/no): ")

if demand  == "high" and weekend == "yes":
    base = base *1.2 * 1.1  # or we can write 1.3 
elif demand == "high":
    base = base * 1.2
elif weekend == "yes":
    base = base * 1.1       
    
print("Final Price: ", base)