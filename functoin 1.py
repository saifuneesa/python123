# 1. definning a function




# types of arguments
# 1 positional arguments
# 2 keyword arguments to a function in the order i which parameters passed
def position(name,age):
    return f"my name{name},age is{age}"
print(position("saifu",20))


# 3default arguments
def greet(msg="hello",name="saifu"):
    print(f"{msg},{name}!")
    print(greet())

 # docstrings  # adding documentetion to functions
def add(a,b):
    """This function adds two numbers."""
    return a+b   
print(add.__doc__)

# 2.lamba function
#types of phython function

#lamba functions are anonymous functions in phython,do not use def keyword
add = lambda a, b: a + b 
print(add(3, 5)) 

# used inside another function,argument to heigher order function,such as map,filter,reduce

# 4 heigher function

def increment(n): 
 return lambda x: x + n 
add_5 = increment(5) 
print(add_5(10))

# 5. Function Scope 




