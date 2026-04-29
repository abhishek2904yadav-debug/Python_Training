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