# --------------------------------------------
# PYTHON DATATYPES WITH BUILT-INS & METHODS
# --------------------------------------------

# INTEGER
num = 10                 # int value
print(num)               # 10
print(type(num))         # <class 'int'>

# FLOAT
pi = 3.14                # float value
print(pi)                # 3.14
print(type(pi))          # <class 'float'>

# STRING
name = "Abhishek"        # string value
print(name.upper())      # built-in method → ABHISHEK
print(name.lower())      # abhisehk
print(len(name))         # built-in function → length of string

# BOOLEAN
is_login = True          # bool value
print(is_login)          # True
print(type(is_login))    # <class 'bool'>

# COMPLEX NUMBER
c = 2 + 3j               # complex number
print(c.real)            # 2.0 → real part
print(c.imag)            # 3.0 → imaginary part

# LIST (ordered + mutable)
fruits = ["apple", "banana", "mango"]
print(fruits[0])         # apple
fruits.append("orange")  # add element
fruits.remove("banana")  # remove element
print(fruits)            # ['apple', 'mango', 'orange']
print(len(fruits))       # 3

# TUPLE (ordered + immutable)
info = (10, 20, 30)
print(info[1])           # 20
print(len(info))         # 3
print(info.count(20))    # count occurrences
print(info.index(30))    # returns index of 30

# SET (unordered + unique values)
myset = {1, 2, 2, 3}
print(myset)             # {1, 2, 3} duplicates removed
myset.add(4)             # add element
myset.remove(1)          # remove element
print(myset)             # {2, 3, 4}

# DICTIONARY (key-value pairs)
student = {"name": "Abhi", "age": 22}
print(student["name"])        # Abhi
student["city"] = "Indore"    # add new key-value
student.update({"age": 23})   # modify value
print(student.keys())         # dict keys
print(student.values())       # dict values
print(student.items())        # all items

# NONE TYPE
x = None
print(x)                      # None
print(type(x))                # <class 'NoneType'>
