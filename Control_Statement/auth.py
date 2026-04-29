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
