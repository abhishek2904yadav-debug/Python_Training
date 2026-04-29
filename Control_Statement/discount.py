# Q.5 :--If amount ≥5000 → 20% discount 
# If ≥3000 → 10% 
# Else → no discount 
# If user is premium → extra 5%  :::: Tag: Capgemini 2022  
        
        
amt  = int(input("Enter the amount: "))
premium = input(" premium membership? (yes/no): ")

if amt >= 5000:
    amt = amt *0.8
elif amt >= 3000:
    amt = amt * 0.9

if premium == "yes":
    amt = amt * 0.95

print("Final Amount: ", amt)