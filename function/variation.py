# Function : A function is a block of code which only runs when it is called. You can pass data, known as parameters, into a function. A function can return data as a result.

# Syntax of function
# def function_name(list of arguments): 
#     #body

# no argument no return type

def greet():
    print("Hello, Kaha ho bhai milo zara")
greet()

# no return with argument

def greet(name):
    print(name,"Sab khairiyat hai")
    # print(name, "Sab khairiyat hai", sep = "@")
greet("Nayan")    

# with return no argument

def greetings():
    return "sab khairiyat hai "

name  = greetings()
print(name)


# with argument with return 

def greetings(name):
    return "sab khairiyat hai !!" + name 
name = greetings("Nayan")
print(name)

