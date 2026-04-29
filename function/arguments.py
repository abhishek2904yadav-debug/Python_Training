#1.--  positional arguments are the most common type of arguments in Python. They are passed to a function in the order they are defined. For example:```python
"""
def profile(name, age):
    print("Name:", name)
    print("Age:", age)
profile("Abhi", 25)  # positional arguments it accepts the value in the order they are defined in the function  

"""

# 2.-- default arguments are used when you want to provide a default value for an argument in case the caller does not provide one. For example:```python   


def profile(name, age, alive = "Yes"):
    print("Name:", name)
    print("Age:", age)
    print("Alive:", alive)
profile("abhishek", 25)  # default argument it will take the default value if we do not provide any value for alive
profile("Abhi", 25, "No") # here we are providing the value for alive so it will take the value provided by us instead of the default value


