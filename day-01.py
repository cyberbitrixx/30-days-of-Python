""" Multi-line comment in Python. """
# Sigle-line comment in Python.

# Basic operators in Python
print (2 + 3) # Addition
print(23 - 123) # Subtraction
print(23 * 23) # Multiplication
print(3 ** 2) # Exponential (возведення в ступінь / 3 * 3 * 3)
print(6 / 2) # Division
print(2487 % 23) # Modulus/divide and return the remainder
print(234 // 5) # Floor division operator/divide and remove the remainder

# Data types and lists in Python
# *a list in Python is similar to arrays in Swift, but they are more flexible and can hold different types of data.

my_list = [235, "String", -235, False, True, "another String", 0.235245, 23.46] # Different types inside the list

# Dictionaries
# key : value
# unordered
{
    "name": "Sonya",
    "age": "23",
    "occupation": ["creator", "explorer"],
    "stack": ["Swift", "C++", "Python", "Objective-C", "etc."]
}

# Tuples
# ordered
# immutable - once created, values can't be changed

("Earth", "Jupiter", "Mars", "Neptune", "Venus", "Uranus", "Saturn", "Mercury") # Planets
("James", "Sophie", "Julia", "Michael", "Autumn") # Names

# Sets
# order in a set doesn't matter
# like in Mathematics, a set stores unique values

{3.14, 9.234, 2.7}
{2, 4, 6, 8, 10}

# type() function is used in Python to check data type of variables/data

print(type(10))
print(type("Broadway"))
print(type(False))
print(type(3.14))
print(type({23, 2345, 5}))
print(type(("akdsj", "akdjh", "gkdjr")))
print(type([234, "akdjfh"]))
print(type({"name": "Sonya"}))

# Euclidean distance challenge
# Write an example for different Python data types such as Number(Integer, Float, Complex), String, Boolean, List, Tuple, Set and Dictionary.
# Find an Euclidean distance between (2, 3) and (10, 8)

import math

distance = math.sqrt((10 - 2) ** 2 + (8 - 3) ** 2)
print(distance)

distance2 = (10 - 2) ** 2 + (8 - 3) ** 2
print(distance2)