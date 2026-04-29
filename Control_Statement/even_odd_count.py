#Q.6:--Game checks numbers till 0 is entered. Count odd & even numbers. ::Tag: Cognizant 2023  

num = int(input("enter a no."))
even,odd = 0,0
while(num):
    if num % 2 == 0:
        even += 1
    else:
        odd += 1
        
    num = int(input("Enter no. :"))
print("Even Count :", even)        
print("Odd Count :", odd) 
