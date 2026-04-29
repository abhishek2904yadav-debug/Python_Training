# Q.3 :-- A smart traffic system tracks overspeeding vehicles. If speed > 80 → fine ₹500. If >100 → ₹1000. 
# If repeated violation → double fine. 

speed = int(input("Enter the speed of the vehicle: "))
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
print("Fine: ", fine)