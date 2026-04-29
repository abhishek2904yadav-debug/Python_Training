#q.1--- You Own a parking Lot and you have a different pricing for different no of 





no_of_hours = float(input("Hours spend : "))
Bill = 0

if no_of_hours <= 2:
    Bill = no_of_hours * 100
elif no_of_hours <= 5:
    Bill = 2*100 + (no_of_hours - 2)*50
else:
    Bill = 2*100 + 3*50 + (no_of_hours - 5) *25
print("Total Bill: ", Bill)
