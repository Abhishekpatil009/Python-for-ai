# --------------------------------------------
# PYTHON FUNCTIONS WITH EXAMPLES
# --------------------------------------------

# BUILT-IN FUNCTIONS
print("Hello")                 # prints text

print(type(100))               # type checking

print(len([1, 2, 3]))          # length of list

print(max([1, 5, 3]))          # largest element

print(min([1, 5, 3]))          # smallest element

print(sum([1, 2, 3]))          # sum of elements

print(sorted([3, 1, 2]))       # sorted list


# TYPE CASTING FUNCTIONS
print(int("5"))                # convert string to int → 5
print(float(5))                # convert int to float → 5.0
print(str(10))                 # convert int to string → "10"


# USER DEFINED FUNCTION
def greet(name):               # function with parameter
    return "Hello " + name

print(greet("Abhishek"))       # Hello Abhishek


# FUNCTION WITH MULTIPLE PARAMETERS
def add(a, b):
    return a + b

print(add(10, 20))             # 30


# DEFAULT PARAMETERS
def multiply(a, b=2):          # b has default value
    return a * b

print(multiply(5))             # 10


# LAMBDA FUNCTION
square = lambda x: x * x
print(square(6))               # 36
