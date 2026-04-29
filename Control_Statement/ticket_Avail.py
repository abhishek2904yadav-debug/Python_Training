# Q.9:-- Seats available → confirm 
# Else → waitlist 
# If VIP → override 

avail = 0 
Seats = int(input("Seats Required :"))
Vip = input("Enter Vip Status?(yes/no) : ")

if Vip == "yes" or Seats <= avail:
    print("ticket Confirmed")
else:
    print("Waiting...")
