# -------------------------------------------------------
# PYTHON: STRING + PRINT STATEMENTS + RETURN STATEMENTS
# -------------------------------------------------------

# 1. PRINTING SIMPLE STRINGS
print("Hello World")                   # prints text
print("My name is Abhishek")           # prints string

# 2. PRINTING VARIABLES + VALUES
name = "Abhi"
age = 22
print(name)                            # prints variable value
print(age)                             # prints integer value

# 3. PRINTING STRING + VARIABLE TOGETHER
print("My name is", name)              # comma separates arguments
print("My age is " + str(age))         # concatenation needs str()

# 4. USING F-STRINGS (BEST METHOD)
print(f"My name is {name}")            # formatted string
print(f"I am {age} years old")         # embed value inside {}

# 5. USING format()
print("My name is {}".format(name))    # format method
print("I am {} years old".format(age)) # same output

# 6. MULTI-LINE STRING (TRIPLE QUOTES)
description = """
This is a multi-line string,
used for paragraphs,
messages, or documentation.
"""
print(description)                     # prints entire block

# 7. PRINTING WITH ESCAPE CHARACTERS
print("Hello\nWorld")                  # new line
print("He said \"Hello\"")             # escape double quotes
print("Path: C:\\Users\\Abhi")         # print backslash

# 8. PRINTING WITHOUT NEW LINE
print("Hello", end=" ")                # stays on same line
print("Abhi")                          # output: Hello Abhi

# 9. PRINTING WITH SEPARATOR
print("A", "B", "C", sep="-")          # A-B-C

# -------------------------------------------------------
# RETURN STATEMENTS
# -------------------------------------------------------

# 10. SIMPLE FUNCTION WITH RETURN
def add(a, b):
    return a + b                       # returns value

result = add(5, 10)
print(result)                          # 15

# 11. RETURNING STRING
def greet(user):
    return f"Hello {user}"             # returns string

msg = greet("Abhi")
print(msg)                             # Hello Abhi

# 12. RETURNING MULTIPLE VALUES (TUPLE)
def profile():
    return "Abhi", 22, "Indore"        # returns 3 values

name, age, city = profile()
print(name, age, city)                 # Abhi 22 Indore

# 13. FUNCTION WITH NO RETURN (returns None)
def hello():
    print("This is a print inside a function")

value = hello()                        # function is executed
print(value)                           # None (because no return)

# 14. FUNCTION WITH CONDITIONAL RETURN
def check_age(age):
    if age >= 18:
        return "Adult"                 # returns string
    return "Minor"                     # default return

print(check_age(22))                   # Adult
print(check_age(15))                   # Minor

# 15. RETURNING LIST
def get_numbers():
    return [1, 2, 3, 4]

numbers = get_numbers()
print(numbers)                         # prints list

# 16. RETURNING DICTIONARY
def get_user():
    return {"name": "Abhi", "role": "Developer"}

user_data = get_user()
print(user_data)                       # {'name': 'Abhi', 'role': 'Developer'}

# 17. RETURNING A FUNCTION RESULT DIRECTLY IN PRINT
print(add(20, 30))                     # 50 without storing variable
